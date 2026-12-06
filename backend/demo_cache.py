"""Pre-verified cached demo cases for reliable, instant offline/hackathon demonstrations."""

from typing import Dict
from catalogue import CURATED_LEARNING_CATALOGUE
from prompts import (
    AuditReport,
    EvidenceCitation,
    InterviewQuestion,
    OwnershipSummary,
    RejectedCitation,
    UnderemploymentAlert,
    VerifiedCompetency,
    VerifierSummary,
)

DEMO_CASES: Dict[str, AuditReport] = {
    "demo-ai-grad": AuditReport(
        repo_name="amira-dev-my/smart-clinic-triage-api",
        authenticity_score=88,
        authenticity_notes=(
            "14 incremental commits over 3 weeks with descriptive messages ('feat: add pydantic triage schema', "
            "'fix: handle gemini timeout'). Original FastAPI + Gemini implementation, not boilerplate."
        ),
        jd_title="Junior AI & Backend Engineer (Kuala Lumpur)",
        jd_level="Junior",
        jd_match_percentage=78,
        passport_id="demo-ai-my26",
        verified_proven_count=4,
        partial_count=1,
        missing_count=1,
        verifier_summary=VerifierSummary(
            total_proposed=7,
            verified_count=5,
            documented_count=1,
            rejected_count=1,
        ),
        rejected_citations=[
            RejectedCitation(
                mymahir_id="MM-SPEC-OPS-05",
                skill_name="Software Testing & Deployment Readiness",
                file_path="tests/test_triage_pipeline.py",
                code_excerpt="def test_triage_latency(): assert response.status_code == 200",
                reason="Hallucinated file path: file does not exist in repository tree.",
            )
        ],
        ownership=OwnershipSummary(
            total_commits_checked=14,
            unique_authors=["Amira Nabilah"],
            is_fork=False,
            commit_sha="a8f31c2",
        ),
        underemployment_alert=UnderemploymentAlert(
            is_underemployed=False,
            target_role_level="Junior",
            proven_level="Junior / Associate ICT & AI Engineer",
            reason="",
            suggested_roles=[],
        ),
        competencies=[
            VerifiedCompetency(
                mymahir_id="MM-TECH-AI-01",
                skill_name="AI & LLM System Integration",
                tier="Technology",
                proficiency_score=90,
                status="Proven",
                trust_level="Verified",
                jd_phrase="Integrate LLMs (Gemini / OpenAI) with structured JSON outputs",
                citations=[
                    EvidenceCitation(
                        file_path="app/services/triage_llm.py",
                        code_excerpt=(
                            "response = client.models.generate_content(\n"
                            "    model='gemini-2.5-flash',\n"
                            "    config=types.GenerateContentConfig(response_schema=TriageResult, temperature=0.1)\n"
                            ")"
                        ),
                        explanation="Uses google-genai with Pydantic response_schema enforcement and low temperature.",
                        trust_level="Verified",
                        line_start=24,
                        line_end=28,
                        github_url="https://github.com/amira-dev-my/smart-clinic-triage-api/blob/a8f31c2/app/services/triage_llm.py#L24-L28",
                    )
                ],
            ),
            VerifiedCompetency(
                mymahir_id="MM-TECH-BE-02",
                skill_name="API & Backend Architecture",
                tier="Technology",
                proficiency_score=86,
                status="Proven",
                trust_level="Verified",
                jd_phrase="Build RESTful APIs using Python (FastAPI) with Pydantic validation",
                citations=[
                    EvidenceCitation(
                        file_path="app/main.py",
                        code_excerpt=(
                            "@app.post('/api/v1/triage', response_model=TriageResult)\n"
                            "async def run_triage(payload: TriageRequest):"
                        ),
                        explanation="Async FastAPI endpoint with typed Pydantic request and response contracts.",
                        trust_level="Verified",
                        line_start=41,
                        line_end=43,
                        github_url="https://github.com/amira-dev-my/smart-clinic-triage-api/blob/a8f31c2/app/main.py#L41-L43",
                    )
                ],
            ),
            VerifiedCompetency(
                mymahir_id="MM-TECH-DATA-03",
                skill_name="Data Engineering & Persistence",
                tier="Technology",
                proficiency_score=76,
                status="Proven",
                trust_level="Verified",
                jd_phrase="Design relational or NoSQL data models with safe parameterized queries",
                citations=[
                    EvidenceCitation(
                        file_path="app/db/models.py",
                        code_excerpt=(
                            "class TriageLog(Base):\n"
                            "    __tablename__ = 'triage_logs'\n"
                            "    id = Column(Integer, primary_key=True, index=True)"
                        ),
                        explanation="Defines SQLAlchemy ORM model preventing raw SQL injection.",
                        trust_level="Verified",
                        line_start=9,
                        line_end=12,
                        github_url="https://github.com/amira-dev-my/smart-clinic-triage-api/blob/a8f31c2/app/db/models.py#L9-L12",
                    )
                ],
            ),
            VerifiedCompetency(
                mymahir_id="MM-SPEC-SEC-04",
                skill_name="Secure Coding & Data Governance (PDPA-Aligned)",
                tier="Specific",
                proficiency_score=82,
                status="Proven",
                trust_level="Verified",
                jd_phrase="Follow PDPA-aligned secure coding practices (env vars, zero hardcoded secrets)",
                citations=[
                    EvidenceCitation(
                        file_path="app/config.py",
                        code_excerpt="GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', '')",
                        explanation="Loads credentials via environment variables without hardcoding secrets.",
                        trust_level="Verified",
                        line_start=6,
                        line_end=6,
                        github_url="https://github.com/amira-dev-my/smart-clinic-triage-api/blob/a8f31c2/app/config.py#L6-L6",
                    )
                ],
            ),
            VerifiedCompetency(
                mymahir_id="MM-BASIC-DOC-06",
                skill_name="Technical Communication & Collaboration",
                tier="Basic",
                proficiency_score=55,
                status="Partial",
                trust_level="Documented",
                jd_phrase="Maintain clear README architecture docs and atomic Git commits",
                citations=[
                    EvidenceCitation(
                        file_path="README.md",
                        code_excerpt="## Architecture\nFastAPI backend -> Gemini 2.5 Flash -> PostgreSQL",
                        explanation="Provides high-level setup and architecture overview in README.",
                        trust_level="Documented",
                        line_start=12,
                        line_end=13,
                        github_url="https://github.com/amira-dev-my/smart-clinic-triage-api/blob/a8f31c2/README.md#L12-L13",
                    )
                ],
            ),
            VerifiedCompetency(
                mymahir_id="MM-SPEC-OPS-05",
                skill_name="Software Testing & Deployment Readiness",
                tier="Specific",
                proficiency_score=0,
                status="Missing",
                trust_level="Self-reported",
                jd_phrase="Write automated unit tests (Pytest/Jest) and provide Dockerfile",
                citations=[],
            ),
        ],
        critical_gaps=[
            "No automated Pytest test suite or Dockerfile found in the repository.",
        ],
        mock_interview_questions=[
            InterviewQuestion(
                target_file="app/services/triage_llm.py",
                question="In app/services/triage_llm.py, what happens if the Gemini API times out or returns a 429 rate-limit error during peak clinic hours?",
                what_good_looks_like="Exponential backoff retries, timeout budgets, circuit-breaker fallback, and graceful HTTP 503 handling.",
            ),
            InterviewQuestion(
                target_file="app/main.py",
                question="How does run_triage in app/main.py protect against prompt injection when patient symptom notes are passed to the LLM?",
                what_good_looks_like="Strict system/user delimiter separation, Pydantic input length/character validation, and deterministic post-LLM output checks.",
            ),
            InterviewQuestion(
                target_file="app/db/models.py",
                question="Under Malaysia's PDPA 2024, what patient fields should never be logged in TriageLog and how would you enforce retention limits?",
                what_good_looks_like="Excluding MyKad/IC and direct PII, pseudonymizing IDs, and implementing automated TTL/deletion jobs.",
            ),
        ],
        learning_paths=[
            CURATED_LEARNING_CATALOGUE["MM-SPEC-OPS-05"],
            CURATED_LEARNING_CATALOGUE["MM-BASIC-DOC-06"],
        ],
        is_cached_demo=True,
    ),
    "demo-underemployment": AuditReport(
        repo_name="hakim-uitm/fyp-iot-hydroponics-api",
        authenticity_score=84,
        authenticity_notes=(
            "11 commits by Hakim Roslan across 4 weeks. Implements FastAPI telemetry ingestion and ML anomaly detection."
        ),
        jd_title="Admin & Data Entry Clerk (Selangor)",
        jd_level="Semi-Skilled",
        jd_match_percentage=95,
        passport_id="demo-underemp26",
        verified_proven_count=3,
        partial_count=1,
        missing_count=2,
        verifier_summary=VerifierSummary(
            total_proposed=4,
            verified_count=3,
            documented_count=1,
            rejected_count=0,
        ),
        rejected_citations=[],
        ownership=OwnershipSummary(
            total_commits_checked=11,
            unique_authors=["Hakim Roslan"],
            is_fork=False,
            commit_sha="d41e90b",
        ),
        underemployment_alert=UnderemploymentAlert(
            is_underemployed=True,
            target_role_level="Semi-Skilled",
            proven_level="Junior / Associate ICT & AI Engineer",
            reason=(
                "You proved 3 MyMahir ICT/AI competencies with verified code, which exceeds the requirements "
                "for 'Admin & Data Entry Clerk (Selangor)' (Semi-Skilled). 66.0% of Malaysian graduates aged <=24 "
                "work below their skill level (DOSM, 2024)."
            ),
            suggested_roles=[
                "Junior AI & Backend Engineer (RM3,800 - RM5,000)",
                "Junior Full-Stack Software Developer (RM3,500 - RM4,800)",
                "Associate Data & API Engineer (RM3,600 - RM4,800)",
            ],
        ),
        competencies=[
            VerifiedCompetency(
                mymahir_id="MM-TECH-BE-02",
                skill_name="API & Backend Architecture",
                tier="Technology",
                proficiency_score=85,
                status="Proven",
                trust_level="Verified",
                jd_phrase="Data handling & structured input",
                citations=[
                    EvidenceCitation(
                        file_path="src/api/telemetry.py",
                        code_excerpt="@router.post('/sensors/ingest')\nasync def ingest_reading(reading: SensorReading):",
                        explanation="Validates and ingests IoT sensor telemetry via FastAPI.",
                        trust_level="Verified",
                        line_start=18,
                        line_end=19,
                        github_url="https://github.com/hakim-uitm/fyp-iot-hydroponics-api/blob/d41e90b/src/api/telemetry.py#L18-L19",
                    )
                ],
            ),
            VerifiedCompetency(
                mymahir_id="MM-TECH-DATA-03",
                skill_name="Data Engineering & Persistence",
                tier="Technology",
                proficiency_score=80,
                status="Proven",
                trust_level="Verified",
                jd_phrase="Prepare summary reports & manage records",
                citations=[
                    EvidenceCitation(
                        file_path="src/etl/clean_metrics.py",
                        code_excerpt="df = pd.read_csv(buffer).dropna(subset=['ph_level', 'ec_value'])",
                        explanation="Cleans sensor time-series data using Pandas.",
                        trust_level="Verified",
                        line_start=14,
                        line_end=14,
                        github_url="https://github.com/hakim-uitm/fyp-iot-hydroponics-api/blob/d41e90b/src/etl/clean_metrics.py#L14-L14",
                    )
                ],
            ),
            VerifiedCompetency(
                mymahir_id="MM-SPEC-SEC-04",
                skill_name="Secure Coding & Data Governance (PDPA-Aligned)",
                tier="Specific",
                proficiency_score=78,
                status="Proven",
                trust_level="Verified",
                jd_phrase="Safe file and record management",
                citations=[
                    EvidenceCitation(
                        file_path=".env.example",
                        code_excerpt="DATABASE_URL=postgresql://user:pass@localhost:5432/hydro",
                        explanation="Separates database credentials into environment configuration.",
                        trust_level="Verified",
                        line_start=1,
                        line_end=1,
                        github_url="https://github.com/hakim-uitm/fyp-iot-hydroponics-api/blob/d41e90b/.env.example#L1-L1",
                    )
                ],
            ),
            VerifiedCompetency(
                mymahir_id="MM-BASIC-DOC-06",
                skill_name="Technical Communication & Collaboration",
                tier="Basic",
                proficiency_score=55,
                status="Partial",
                trust_level="Documented",
                jd_phrase="Documentation",
                citations=[
                    EvidenceCitation(
                        file_path="README.md",
                        code_excerpt="# Smart Hydroponics Telemetry FYP",
                        explanation="Includes project overview in README.",
                        trust_level="Documented",
                        line_start=1,
                        line_end=1,
                        github_url="https://github.com/hakim-uitm/fyp-iot-hydroponics-api/blob/d41e90b/README.md#L1-L1",
                    )
                ],
            ),
            VerifiedCompetency(
                mymahir_id="MM-TECH-AI-01",
                skill_name="AI & LLM System Integration",
                tier="Technology",
                proficiency_score=0,
                status="Missing",
                trust_level="Self-reported",
                citations=[],
            ),
            VerifiedCompetency(
                mymahir_id="MM-SPEC-OPS-05",
                skill_name="Software Testing & Deployment Readiness",
                tier="Specific",
                proficiency_score=0,
                status="Missing",
                trust_level="Self-reported",
                citations=[],
            ),
        ],
        critical_gaps=[
            "Consider applying for Junior Backend / Data Engineering roles instead of Semi-Skilled clerical work.",
        ],
        mock_interview_questions=[
            InterviewQuestion(
                target_file="src/api/telemetry.py",
                question="How would you handle burst traffic if 500 hydroponic sensors post to /sensors/ingest simultaneously?",
                what_good_looks_like="Async batching, message queues, connection pooling, and rate limiting.",
            ),
            InterviewQuestion(
                target_file="src/etl/clean_metrics.py",
                question="Why did you drop rows with missing ph_level instead of imputing them, and how does that affect downstream alerts?",
                what_good_looks_like="Trade-off between data integrity vs. sensor dropout bias, forward-fill vs. anomaly flagging.",
            ),
            InterviewQuestion(
                target_file=".env.example",
                question="What steps ensure DATABASE_URL never leaks into client bundles or error tracebacks?",
                what_good_looks_like=".gitignore enforcement, secret masking in logs, disabling debug tracebacks in production.",
            ),
        ],
        learning_paths=[
            CURATED_LEARNING_CATALOGUE["MM-TECH-AI-01"],
            CURATED_LEARNING_CATALOGUE["MM-SPEC-OPS-05"],
        ],
        is_cached_demo=True,
    ),
}
