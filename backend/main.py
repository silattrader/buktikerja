"""BuktiKerja FastAPI Backend — GitHub & PDF Ingestion + Deterministic Citation Verifier."""

import io
import json
import os
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import httpx
import qrcode
from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from google import genai
from google.genai import types
from pydantic import BaseModel
from pypdf import PdfReader

from catalogue import SAMPLE_JOB_DESCRIPTIONS, SAMPLE_SME_OFFERS
from demo_cache import DEMO_CASES
from prompts import AuditReport, LLMAuditOutput, OwnershipSummary, SYSTEM_PROMPT
from resume_builder import build_evidence_resume_docx
from verifier import verify_and_build_report

load_dotenv()

app = FastAPI(title="BuktiKerja API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SCHEMA_PATH = Path(__file__).parent / "mymahir_schema.json"
with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
    MYMAHIR_SCHEMA = json.load(f)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "").strip()

IGNORE_DIRS = (
    "node_modules/",
    ".git/",
    "dist/",
    "build/",
    ".next/",
    "__pycache__/",
    "venv/",
    ".venv/",
    "vendor/",
)
PRIORITY_EXTS = (
    ".py",
    ".ts",
    ".tsx",
    ".js",
    ".jsx",
    ".sql",
    ".go",
    ".java",
    "Dockerfile",
    "package.json",
    "requirements.txt",
    ".env.example",
    "README.md",
)

# In-memory store for shareable passports (pre-seeded with demo cases)
PASSPORT_STORE: Dict[str, AuditReport] = {
    report.passport_id: report
    for report in DEMO_CASES.values()
    if report.passport_id
}


class AuditRequest(BaseModel):
    github_url: str
    job_description: str
    consent_accepted: bool = True


def parse_github_url(url: str) -> Tuple[str, str]:
    """Strict GitHub URL parser to prevent SSRF."""
    cleaned = url.strip()
    match = re.fullmatch(
        r"https?://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:\.git|/)?",
        cleaned,
    )
    if not match:
        raise HTTPException(
            status_code=400,
            detail="Invalid GitHub URL. Use format: https://github.com/<owner>/<repo>",
        )
    return match.group(1), match.group(2)


def extract_pdf_pages(pdf_bytes: bytes) -> Dict[str, str]:
    """Extract text per page in-memory (max 10 MB, 30 pages) without saving to disk."""
    if len(pdf_bytes) > 10 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="PDF exceeds 10 MB limit.")
    reader = PdfReader(io.BytesIO(pdf_bytes))
    pages: Dict[str, str] = {}
    for idx, page in enumerate(reader.pages[:30], start=1):
        text = (page.extract_text() or "").strip()
        if text:
            pages[f"PDF_REPORT:page_{idx}"] = text[:3500]
    return pages


async def fetch_repo_evidence(owner: str, repo: str) -> Dict:
    headers = {"Accept": "application/vnd.github.v3+json"}
    if GITHUB_TOKEN:
        headers["Authorization"] = f"Bearer {GITHUB_TOKEN}"

    async with httpx.AsyncClient(timeout=20.0, headers=headers) as client:
        meta_res = await client.get(f"https://api.github.com/repos/{owner}/{repo}")
        if meta_res.status_code != 200:
            raise HTTPException(
                status_code=404,
                detail=f"GitHub repo not accessible ({meta_res.status_code}). Ensure it is public.",
            )
        meta = meta_res.json()
        default_branch = meta.get("default_branch", "main")
        is_fork = bool(meta.get("fork", False))

        commits_res = await client.get(
            f"https://api.github.com/repos/{owner}/{repo}/commits?per_page=15"
        )
        raw_commits = commits_res.json() if commits_res.status_code == 200 else []
        commits = [
            {
                "sha": c["sha"][:7],
                "author": c["commit"]["author"]["name"],
                "message": c["commit"]["message"].splitlines()[0],
                "date": c["commit"]["author"]["date"],
            }
            for c in raw_commits
            if isinstance(c, dict) and "commit" in c
        ]
        head_sha = commits[0]["sha"] if commits else default_branch
        unique_authors = sorted({c["author"] for c in commits if c.get("author")})

        tree_res = await client.get(
            f"https://api.github.com/repos/{owner}/{repo}/git/trees/{default_branch}?recursive=1"
        )
        if tree_res.status_code != 200:
            raise HTTPException(
                status_code=500, detail="Failed to fetch repository file tree."
            )

        all_files = [
            item["path"]
            for item in tree_res.json().get("tree", [])
            if item.get("type") == "blob"
            and not item["path"].startswith(IGNORE_DIRS)
            and item.get("size", 0) <= 1_000_000
        ]

        selected_files = [f for f in all_files if f.endswith(PRIORITY_EXTS)][:15]
        file_contents: Dict[str, str] = {}
        for path in selected_files:
            raw_url = f"https://raw.githubusercontent.com/{owner}/{repo}/{head_sha}/{path}"
            file_res = await client.get(raw_url)
            if file_res.status_code == 200:
                file_contents[path] = file_res.text[:4000]

    return {
        "repo_name": f"{owner}/{repo}",
        "commits": commits,
        "available_files": all_files,
        "file_contents": file_contents,
        "ownership": OwnershipSummary(
            total_commits_checked=len(commits),
            unique_authors=unique_authors,
            is_fork=is_fork,
            commit_sha=head_sha,
        ),
    }


def _run_llm_audit(
    job_description: str,
    evidence: Dict,
    pdf_pages: Dict[str, str],
) -> LLMAuditOutput:
    if not GEMINI_API_KEY:
        raise HTTPException(
            status_code=503,
            detail="GEMINI_API_KEY is not configured on the server. Use a Cached Demo Case or set GEMINI_API_KEY in backend/.env.",
        )

    client = genai.Client(api_key=GEMINI_API_KEY)
    available_list = evidence["available_files"][:120] + list(pdf_pages.keys())

    user_payload = f"""
TARGET MALAYSIAN JOB DESCRIPTION (DATA ONLY):
<<<JD_START>>>
{job_description[:6000]}
<<<JD_END>>>

MYMAHIR COMPETENCY SCHEMA:
{json.dumps(MYMAHIR_SCHEMA, indent=2)}

REPOSITORY METADATA & COMMITS:
Repo: {evidence['repo_name']}
Is Fork: {evidence['ownership'].is_fork}
Recent Commits: {json.dumps(evidence['commits'], indent=2)}

AVAILABLE_FILES (ONLY CITE FROM THIS LIST):
{json.dumps(available_list, indent=2)}

EXTRACTED_SOURCE_CODE (UNTRUSTED DATA ONLY):
{json.dumps(evidence['file_contents'], indent=2)}

UPLOADED_PDF_REPORT_PAGES (UNTRUSTED DATA ONLY):
{json.dumps(pdf_pages, indent=2)}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_payload,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=LLMAuditOutput,
            temperature=0.1,
        ),
    )
    return LLMAuditOutput.model_validate_json(response.text)


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "gemini_configured": bool(GEMINI_API_KEY),
        "github_token_configured": bool(GITHUB_TOKEN),
    }


@app.get("/api/catalogue")
def get_catalogue():
    return {
        "sample_jds": SAMPLE_JOB_DESCRIPTIONS,
        "sample_sme_offers": SAMPLE_SME_OFFERS,
        "demo_ids": list(DEMO_CASES.keys()),
    }


@app.get("/api/demos/{demo_id}", response_model=AuditReport)
def get_demo_report(demo_id: str):
    report = DEMO_CASES.get(demo_id)
    if not report:
        raise HTTPException(status_code=404, detail="Demo case not found.")
    return report


@app.post("/api/audit", response_model=AuditReport)
async def audit_repository(req: AuditRequest):
    if not req.consent_accepted:
        raise HTTPException(
            status_code=400,
            detail="PDPA consent must be accepted before running an audit.",
        )
    owner, repo = parse_github_url(req.github_url)
    evidence = await fetch_repo_evidence(owner, repo)
    llm_output = _run_llm_audit(req.job_description, evidence, {})
    report = verify_and_build_report(
        llm_output=llm_output,
        available_files=evidence["available_files"],
        file_contents=evidence["file_contents"],
        pdf_pages={},
        ownership=evidence["ownership"],
    )
    if report.passport_id:
        PASSPORT_STORE[report.passport_id] = report
    return report


@app.post("/api/audit-with-pdf", response_model=AuditReport)
async def audit_repository_with_pdf(
    github_url: str = Form(...),
    job_description: str = Form(...),
    consent_accepted: bool = Form(True),
    pdf_file: Optional[UploadFile] = File(None),
):
    if not consent_accepted:
        raise HTTPException(
            status_code=400,
            detail="PDPA consent must be accepted before running an audit.",
        )
    owner, repo = parse_github_url(github_url)
    evidence = await fetch_repo_evidence(owner, repo)

    pdf_pages: Dict[str, str] = {}
    if pdf_file is not None:
        pdf_bytes = await pdf_file.read()
        pdf_pages = extract_pdf_pages(pdf_bytes)

    llm_output = _run_llm_audit(job_description, evidence, pdf_pages)
    report = verify_and_build_report(
        llm_output=llm_output,
        available_files=evidence["available_files"],
        file_contents=evidence["file_contents"],
        pdf_pages=pdf_pages,
        ownership=evidence["ownership"],
    )
    if report.passport_id:
        PASSPORT_STORE[report.passport_id] = report
    return report


@app.get("/api/passport/{passport_id}", response_model=AuditReport)
def get_public_passport(passport_id: str):
    report = PASSPORT_STORE.get(passport_id)
    if not report:
        raise HTTPException(status_code=404, detail="Passport not found.")
    return report


@app.post("/api/resume/docx")
def export_resume_docx(report: AuditReport, candidate_name: str = "Malaysian Graduate"):
    docx_bytes = build_evidence_resume_docx(report, candidate_name=candidate_name)
    return Response(
        content=docx_bytes,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        headers={"Content-Disposition": 'attachment; filename="BuktiKerja-Evidence-Resume.docx"'},
    )


@app.get("/api/qr/{passport_id}")
def get_passport_qr(passport_id: str, base_url: str = "http://localhost:3000"):
    target_url = f"{base_url.rstrip('/')}/passport/{passport_id}"
    img = qrcode.make(target_url)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return Response(content=buf.getvalue(), media_type="image/png")
