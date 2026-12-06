"""Hand-checked Malaysian learning catalogue, sample JDs, and sample SME offers."""

from typing import Dict, List
from prompts import LearningPathItem

SAMPLE_JOB_DESCRIPTIONS: List[Dict[str, str]] = [
    {
        "id": "jd-ai-eng-my",
        "title": "Junior AI & Backend Engineer (Kuala Lumpur)",
        "language": "EN",
        "level": "Junior",
        "description": (
            "Junior AI & Backend Engineer — Kuala Lumpur (RM3,800 - RM5,000)\n"
            "Requirements:\n"
            "- Build RESTful APIs using Python (FastAPI) or Node.js with Pydantic/Zod validation.\n"
            "- Integrate LLMs (Gemini / OpenAI) with structured JSON outputs and prompt-injection safety.\n"
            "- Design relational or NoSQL data models (PostgreSQL/Supabase) with safe parameterized queries.\n"
            "- Follow PDPA-aligned secure coding practices (env vars, .gitignore, zero hardcoded secrets).\n"
            "- Write automated unit tests (Pytest/Jest) and provide Dockerfile for deployment.\n"
            "- Maintain clear README architecture docs and atomic Git commits."
        ),
    },
    {
        "id": "jd-fullstack-bm",
        "title": "Pembangun Perisian Junior / Junior Full-Stack Developer (Penang)",
        "language": "BM/EN",
        "level": "Junior",
        "description": (
            "Jawatan: Pembangun Perisian Junior (Full-Stack) — Bayan Lepas, Pulau Pinang\n"
            "Tanggungjawab & Kemahiran Diperlukan:\n"
            "- Membangunkan antaramuka web moden menggunakan React / Next.js dan Tailwind CSS.\n"
            "- Membina API backend menggunakan FastAPI atau Express dengan pengesahan skema data.\n"
            "- Mengurus pangkalan data SQL/NoSQL serta memastikan keselamatan data mengikut PDPA.\n"
            "- Menulis ujian unit automatik dan dokumentasi teknikal yang jelas dalam README.md."
        ),
    },
    {
        "id": "jd-data-entry-underemp",
        "title": "Admin & Data Entry Clerk (Selangor) — Underemployment Demo",
        "language": "EN",
        "level": "Semi-Skilled",
        "description": (
            "Admin & Data Entry Clerk — Shah Alam, Selangor (RM1,800 - RM2,200)\n"
            "Requirements:\n"
            "- Key in daily invoices and customer records into spreadsheets.\n"
            "- Prepare basic weekly summary reports and file PDF documents.\n"
            "- Basic computer literacy (Microsoft Excel / Google Sheets) and email communication."
        ),
    },
]

CURATED_LEARNING_CATALOGUE: Dict[str, LearningPathItem] = {
    "MM-TECH-AI-01": LearningPathItem(
        skill_name="AI & LLM System Integration",
        programme_title="Jelajah AI MyMahir & AI untuk Rakyat",
        provider="TalentCorp MyMahir / MyDIGITAL",
        cost="Free (Government-funded)",
        mini_project="Add Pydantic structured-output schema validation and retry/fallback handling to your LLM call, then push a commit.",
        url="https://www.mymahir.my/",
    ),
    "MM-TECH-BE-02": LearningPathItem(
        skill_name="API & Backend Architecture",
        programme_title="FastAPI & RESTful API Micro-Credential",
        provider="MDEC / Coursera Malaysia Public Access",
        cost="Free",
        mini_project="Refactor routes into a FastAPI APIRouter with Pydantic request/response models and CORS middleware.",
        url="https://mdec.my/",
    ),
    "MM-TECH-DATA-03": LearningPathItem(
        skill_name="Data Engineering & Persistence",
        programme_title="Data Engineering & SQL Foundations",
        provider="MCMC NADI Digital Learning Hub",
        cost="Free",
        mini_project="Add a SQLAlchemy/Supabase model with parameterized queries and a schema migration script.",
        url="https://www.mcmc.gov.my/",
    ),
    "MM-SPEC-SEC-04": LearningPathItem(
        skill_name="Secure Coding & Data Governance (PDPA-Aligned)",
        programme_title="PDPA 2024 & OWASP Secure Coding Essentials",
        provider="CyberSecurity Malaysia / NACSA Awareness",
        cost="Free",
        mini_project="Add .env.example, enforce os.getenv() for all keys, add input validation, and verify .gitignore excludes secrets.",
        url="https://www.cybersecurity.my/",
    ),
    "MM-SPEC-OPS-05": LearningPathItem(
        skill_name="Software Testing & Deployment Readiness",
        programme_title="CI/CD, Pytest & Containerisation (SKM/NOSS Aligned)",
        provider="Jabatan Pembangunan Kemahiran (SKM via PPT)",
        cost="Free / Subsidised",
        mini_project="Write 3+ Pytest unit tests for core logic and add a multi-stage Dockerfile + GitHub Actions workflow.",
        url="https://www.dsd.gov.my/",
    ),
    "MM-BASIC-DOC-06": LearningPathItem(
        skill_name="Technical Communication & Collaboration",
        programme_title="Technical Documentation & Git Workflow Workshop",
        provider="University Career Centre / TAMAPUSC",
        cost="Free",
        mini_project="Update README.md with architecture diagram, local setup steps, and use conventional atomic commits.",
        url="https://www.talentcorp.com.my/",
    ),
}

SAMPLE_SME_OFFERS = [
    {
        "id": "sme-1",
        "company": "Klang Valley Logistics Tech Sdn Bhd (Sample SME)",
        "role": "Paid 3-Day Micro-Task: FastAPI Invoice Parser",
        "stipend": "RM450 / task + Train-and-Hire pathway",
        "required_skills": ["MM-TECH-BE-02", "MM-SPEC-SEC-04"],
        "is_sample": True,
    },
    {
        "id": "sme-2",
        "company": "Penang Smart Manufacturing SME (Sample SME)",
        "role": "Junior AI Automation Intern (Hybrid)",
        "stipend": "RM1,500/month allowance",
        "required_skills": ["MM-TECH-AI-01", "MM-SPEC-OPS-05"],
        "is_sample": True,
    },
]
