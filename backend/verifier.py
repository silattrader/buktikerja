"""Deterministic (no-AI) citation verifier, status rules, and underemployment checker."""

import re
import uuid
from typing import Dict, List, Optional, Tuple

from catalogue import CURATED_LEARNING_CATALOGUE
from prompts import (
    AuditReport,
    EvidenceCitation,
    LLMAuditOutput,
    OwnershipSummary,
    RejectedCitation,
    UnderemploymentAlert,
    VerifierSummary,
)


def _normalize_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def find_excerpt_lines(
    file_text: str, excerpt: str
) -> Optional[Tuple[int, int]]:
    """Return 1-indexed (line_start, line_end) if excerpt exists verbatim or whitespace-normalized."""
    if not file_text or not excerpt or len(excerpt.strip()) < 4:
        return None

    # 1. Exact substring match
    idx = file_text.find(excerpt)
    if idx != -1:
        line_start = file_text[:idx].count("\n") + 1
        line_end = line_start + excerpt.count("\n")
        return line_start, line_end

    # 2. Line-stripped match (handles indentation differences)
    excerpt_lines = [line.strip() for line in excerpt.strip().splitlines() if line.strip()]
    if not excerpt_lines:
        return None
    file_lines = file_text.splitlines()
    first = excerpt_lines[0]
    for i, line in enumerate(file_lines):
        if first in line:
            # Check subsequent lines match in order within a small window
            matched = True
            end_idx = i
            for j, target in enumerate(excerpt_lines[1:], start=1):
                if i + j >= len(file_lines) or target not in file_lines[i + j]:
                    matched = False
                    break
                end_idx = i + j
            if matched:
                return i + 1, end_idx + 1

    # 3. Whitespace-collapsed fallback
    norm_file = _normalize_ws(file_text)
    norm_excerpt = _normalize_ws(excerpt)
    if len(norm_excerpt) >= 12 and norm_excerpt in norm_file:
        # Approximate line by searching first 20 chars of first non-empty line
        anchor = excerpt_lines[0][:24]
        for i, line in enumerate(file_lines):
            if anchor in line:
                return i + 1, min(len(file_lines), i + len(excerpt_lines))

    return None


def verify_and_build_report(
    llm_output: LLMAuditOutput,
    available_files: List[str],
    file_contents: Dict[str, str],
    pdf_pages: Optional[Dict[str, str]] = None,
    ownership: Optional[OwnershipSummary] = None,
) -> AuditReport:
    """
    Deterministic gate:
    - Verifies every AI-proposed citation against fetched files or uploaded PDF pages.
    - Rejects hallucinated file paths or altered/non-existent code excerpts.
    - Records every rejected citation openly in `rejected_citations`.
    - Computes Proven / Partial / Missing counts, Underemployment Alert, and Learning Paths.
    """
    valid_files = set(available_files)
    pdf_pages = pdf_pages or {}
    ownership = ownership or OwnershipSummary()
    commit_ref = ownership.commit_sha or "main"

    rejected: List[RejectedCitation] = []
    total_proposed = 0
    verified_citations_total = 0
    documented_citations_total = 0

    for comp in llm_output.competencies:
        kept_citations: List[EvidenceCitation] = []
        has_source_code_citation = False
        has_documented_citation = False

        for cit in comp.citations:
            total_proposed += 1
            fp = cit.file_path.strip()

            # Case A: Uploaded PDF report citation (Documented)
            if fp.startswith("PDF_REPORT:"):
                page_text = pdf_pages.get(fp)
                if page_text is None:
                    rejected.append(
                        RejectedCitation(
                            mymahir_id=comp.mymahir_id,
                            skill_name=comp.skill_name,
                            file_path=fp,
                            code_excerpt=cit.code_excerpt,
                            reason="Cited PDF page does not exist in uploaded report.",
                        )
                    )
                    continue
                span = find_excerpt_lines(page_text, cit.code_excerpt)
                if span is None:
                    rejected.append(
                        RejectedCitation(
                            mymahir_id=comp.mymahir_id,
                            skill_name=comp.skill_name,
                            file_path=fp,
                            code_excerpt=cit.code_excerpt,
                            reason="Quoted text was not found verbatim on the cited PDF page.",
                        )
                    )
                    continue
                cit.trust_level = "Documented"
                cit.line_start, cit.line_end = span
                kept_citations.append(cit)
                documented_citations_total += 1
                has_documented_citation = True
                continue

            # Case B: GitHub Repository file citation
            if fp not in valid_files:
                rejected.append(
                    RejectedCitation(
                        mymahir_id=comp.mymahir_id,
                        skill_name=comp.skill_name,
                        file_path=fp,
                        code_excerpt=cit.code_excerpt,
                        reason="Hallucinated file path: file does not exist in repository tree.",
                    )
                )
                continue

            content = file_contents.get(fp)
            if content is None:
                rejected.append(
                    RejectedCitation(
                        mymahir_id=comp.mymahir_id,
                        skill_name=comp.skill_name,
                        file_path=fp,
                        code_excerpt=cit.code_excerpt,
                        reason="File exists in tree but was not in the inspected source set.",
                    )
                )
                continue

            span = find_excerpt_lines(content, cit.code_excerpt)
            if span is None:
                rejected.append(
                    RejectedCitation(
                        mymahir_id=comp.mymahir_id,
                        skill_name=comp.skill_name,
                        file_path=fp,
                        code_excerpt=cit.code_excerpt,
                        reason="Code excerpt could not be matched verbatim in the fetched file.",
                    )
                )
                continue

            line_start, line_end = span
            cit.line_start = line_start
            cit.line_end = line_end
            cit.github_url = (
                f"https://github.com/{llm_output.repo_name}/blob/{commit_ref}/{fp}"
                f"#L{line_start}-L{line_end}"
            )

            is_readme_only = fp.lower().endswith("readme.md")
            if is_readme_only and comp.mymahir_id != "MM-BASIC-DOC-06":
                cit.trust_level = "Documented"
                documented_citations_total += 1
                has_documented_citation = True
            else:
                cit.trust_level = "Verified"
                verified_citations_total += 1
                has_source_code_citation = True

            kept_citations.append(cit)

        comp.citations = kept_citations

        # Deterministic status & trust level enforcement
        if has_source_code_citation:
            comp.status = "Proven"
            comp.trust_level = "Verified"
        elif has_documented_citation:
            comp.status = "Partial"
            comp.trust_level = "Documented"
            comp.proficiency_score = min(comp.proficiency_score, 55)
        else:
            comp.status = "Missing"
            comp.trust_level = "Self-reported"
            comp.proficiency_score = 0

    proven_count = sum(1 for c in llm_output.competencies if c.status == "Proven")
    partial_count = sum(1 for c in llm_output.competencies if c.status == "Partial")
    missing_count = sum(1 for c in llm_output.competencies if c.status == "Missing")

    # Deterministic Underemployment Check
    underemployment = _check_underemployment(
        jd_level=llm_output.jd_level,
        jd_title=llm_output.jd_title,
        proven_count=proven_count,
    )

    # Curated Learning Paths for Partial or Missing competencies
    learning_paths = []
    seen_ids = set()
    for comp in llm_output.competencies:
        if comp.status in ("Missing", "Partial") and comp.mymahir_id not in seen_ids:
            item = CURATED_LEARNING_CATALOGUE.get(comp.mymahir_id)
            if item:
                learning_paths.append(item)
                seen_ids.add(comp.mymahir_id)

    return AuditReport(
        repo_name=llm_output.repo_name,
        authenticity_score=llm_output.authenticity_score,
        authenticity_notes=llm_output.authenticity_notes,
        jd_title=llm_output.jd_title,
        jd_level=llm_output.jd_level,
        jd_match_percentage=llm_output.jd_match_percentage,
        competencies=llm_output.competencies,
        critical_gaps=llm_output.critical_gaps,
        mock_interview_questions=llm_output.mock_interview_questions,
        passport_id=uuid.uuid4().hex[:12],
        verified_proven_count=proven_count,
        partial_count=partial_count,
        missing_count=missing_count,
        verifier_summary=VerifierSummary(
            total_proposed=total_proposed,
            verified_count=verified_citations_total,
            documented_count=documented_citations_total,
            rejected_count=len(rejected),
        ),
        rejected_citations=rejected,
        ownership=ownership,
        underemployment_alert=underemployment,
        learning_paths=learning_paths,
        is_cached_demo=False,
    )


def _check_underemployment(
    jd_level: str, jd_title: str, proven_count: int
) -> UnderemploymentAlert:
    title_lower = jd_title.lower()
    low_skill_keywords = ("clerk", "data entry", "admin", "retail", "cashier", "promoter")
    is_low_role = jd_level in ("Low-Skilled", "Semi-Skilled") or any(
        k in title_lower for k in low_skill_keywords
    )

    if proven_count >= 3 and is_low_role:
        return UnderemploymentAlert(
            is_underemployed=True,
            target_role_level=jd_level,
            proven_level="Junior / Associate ICT & AI Engineer",
            reason=(
                f"You proved {proven_count} MyMahir ICT/AI competencies with verified code, "
                f"which exceeds the requirements for '{jd_title}' ({jd_level}). "
                "66.0% of Malaysian graduates aged <=24 work below their skill level (DOSM, 2024)."
            ),
            suggested_roles=[
                "Junior AI & Backend Engineer (RM3,800 - RM5,000)",
                "Junior Full-Stack Software Developer (RM3,500 - RM4,800)",
                "Associate Data & API Engineer (RM3,600 - RM4,800)",
            ],
        )

    return UnderemploymentAlert(
        is_underemployed=False,
        target_role_level=jd_level,
        proven_level="Junior / Entry" if proven_count >= 2 else "Developing",
        reason="",
        suggested_roles=[],
    )
