"""Unit tests for BuktiKerja deterministic verifier, URL parser, and FastAPI endpoints."""

import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import app, parse_github_url
from prompts import (
    EvidenceCitation,
    InterviewQuestion,
    LLMAuditOutput,
    OwnershipSummary,
    VerifiedCompetency,
)
from verifier import verify_and_build_report


def test_parse_github_url_valid_and_ssrf_rejected():
    assert parse_github_url("https://github.com/owner/repo") == ("owner", "repo")
    assert parse_github_url("https://github.com/owner/repo.git") == ("owner", "repo")
    with pytest.raises(Exception):
        parse_github_url("http://169.254.169.254/latest/meta-data/")
    with pytest.raises(Exception):
        parse_github_url("https://evil.com/github.com/owner/repo")


def test_verifier_rejects_hallucinated_file_and_altered_quote():
    llm_out = LLMAuditOutput(
        repo_name="grad/demo-repo",
        authenticity_score=85,
        authenticity_notes="Iterative commits",
        jd_title="Junior AI Engineer",
        jd_level="Junior",
        jd_match_percentage=75,
        competencies=[
            VerifiedCompetency(
                mymahir_id="MM-TECH-AI-01",
                skill_name="AI & LLM System Integration",
                tier="Technology",
                proficiency_score=90,
                status="Proven",
                citations=[
                    EvidenceCitation(
                        file_path="app/llm.py",
                        code_excerpt="res = client.models.generate_content(model='gemini-2.5-flash')",
                        explanation="Calls Gemini 2.5 Flash.",
                    ),
                    EvidenceCitation(
                        file_path="app/nonexistent.py",
                        code_excerpt="def fake(): pass",
                        explanation="Hallucinated file.",
                    ),
                ],
            ),
            VerifiedCompetency(
                mymahir_id="MM-SPEC-OPS-05",
                skill_name="Software Testing & Deployment Readiness",
                tier="Specific",
                proficiency_score=80,
                status="Proven",
                citations=[
                    EvidenceCitation(
                        file_path="app/llm.py",
                        code_excerpt="assert fake_test_never_existed == True",
                        explanation="Altered quote.",
                    )
                ],
            ),
        ],
        critical_gaps=["Missing Dockerfile"],
        mock_interview_questions=[
            InterviewQuestion(
                target_file="app/llm.py",
                question="Q1",
                what_good_looks_like="A1",
            ),
            InterviewQuestion(
                target_file="app/llm.py",
                question="Q2",
                what_good_looks_like="A2",
            ),
            InterviewQuestion(
                target_file="app/llm.py",
                question="Q3",
                what_good_looks_like="A3",
            ),
        ],
    )

    file_contents = {
        "app/llm.py": "import os\n\nres = client.models.generate_content(model='gemini-2.5-flash')\nprint(res)\n"
    }
    report = verify_and_build_report(
        llm_output=llm_out,
        available_files=["app/llm.py"],
        file_contents=file_contents,
        ownership=OwnershipSummary(total_commits_checked=5, commit_sha="abc1234"),
    )

    assert report.verified_proven_count == 1
    assert report.missing_count == 1
    assert report.verifier_summary.verified_count == 1
    assert report.verifier_summary.rejected_count == 2
    assert len(report.rejected_citations) == 2

    ai_comp = report.competencies[0]
    assert ai_comp.status == "Proven"
    assert ai_comp.citations[0].line_start == 3
    assert ai_comp.citations[0].github_url == (
        "https://github.com/grad/demo-repo/blob/abc1234/app/llm.py#L3-L3"
    )

    ops_comp = report.competencies[1]
    assert ops_comp.status == "Missing"
    assert ops_comp.proficiency_score == 0


def test_api_demos_and_docx_export():
    client = TestClient(app)
    res_health = client.get("/api/health")
    assert res_health.status_code == 200
    assert res_health.json()["status"] == "ok"

    res_demo = client.get("/api/demos/demo-ai-grad")
    assert res_demo.status_code == 200
    data = res_demo.json()
    assert data["verifier_summary"]["rejected_count"] == 1

    res_under = client.get("/api/demos/demo-underemployment")
    assert res_under.status_code == 200
    assert res_under.json()["underemployment_alert"]["is_underemployed"] is True

    res_docx = client.post("/api/resume/docx", json=data)
    assert res_docx.status_code == 200
    assert len(res_docx.content) > 1000
