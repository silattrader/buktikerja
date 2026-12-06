"""Evidence-only ATS-friendly DOCX resume generator."""

import io
from docx import Document
from docx.shared import Pt, Inches
from prompts import AuditReport


def build_evidence_resume_docx(
    report: AuditReport,
    candidate_name: str = "Malaysian Graduate",
) -> bytes:
    """Build a clean, ATS-friendly DOCX resume containing ONLY verified/documented evidence."""
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.7)
        section.bottom_margin = Inches(0.7)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    title = doc.add_heading(candidate_name, level=0)
    title.runs[0].font.size = Pt(18)

    meta = doc.add_paragraph(
        f"Evidence-Backed Skills Passport (BuktiKerja) | Repository: github.com/{report.repo_name} | "
        f"Target Role: {report.jd_title}"
    )
    meta.runs[0].font.size = Pt(9.5)

    doc.add_heading("VERIFIED TECHNICAL COMPETENCIES (TALENTCORP MYMAHIR ALIGNED)", level=1)
    proven_or_partial = [c for c in report.competencies if c.status in ("Proven", "Partial")]
    if not proven_or_partial:
        doc.add_paragraph("No verified competencies recorded yet. Complete a gap mini-project to add proof.")
    else:
        for comp in proven_or_partial:
            p = doc.add_paragraph(style="List Bullet")
            run_head = p.add_run(
                f"{comp.skill_name} [{comp.mymahir_id} | {comp.status} — {comp.trust_level}]"
            )
            run_head.bold = True
            for cit in comp.citations[:2]:
                loc = (
                    f"{cit.file_path} (L{cit.line_start}-L{cit.line_end})"
                    if cit.line_start
                    else cit.file_path
                )
                sub = doc.add_paragraph(f"   Proof ({loc}): {cit.explanation}")
                sub.runs[0].font.size = Pt(9.5)

    doc.add_heading("REPOSITORY AUTHENTICITY & OWNERSHIP", level=1)
    doc.add_paragraph(
        f"Authenticity Score: {report.authenticity_score}/100 | "
        f"Commits Inspected: {report.ownership.total_commits_checked} | "
        f"Fork Status: {'Fork' if report.ownership.is_fork else 'Original Repository'}"
    )
    doc.add_paragraph(report.authenticity_notes)

    doc.add_heading("VERIFICATION INTEGRITY", level=1)
    doc.add_paragraph(
        f"Deterministic Citation Verifier: {report.verifier_summary.verified_count} code citations verified, "
        f"{report.verifier_summary.documented_count} documented citations verified, "
        f"{report.verifier_summary.rejected_count} unverified AI claims rejected."
    )

    buf = io.BytesIO()
    doc.save(buf)
    return buf.getvalue()
