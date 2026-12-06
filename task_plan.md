# BuktiKerja — Task Plan

## Phase 1: Blueprint (Complete)
- [x] Inspect `Information/` folder and synthesize `BuktiKerja-Full-Plan.docx` + `05122026 (NEXUS) Tech Stack`
- [x] Create `project_constitution.md` and `task_plan.md`

## Phase 2: Backend (`backend/`) — FastAPI + Deterministic Verifier (Complete)
- [x] Create `backend/requirements.txt` and `backend/.env.example`
- [x] Create `backend/mymahir_schema.json` (TalentCorp MyMahir ICT & AI Competency Framework)
- [x] Create `backend/prompts.py` (Pydantic schemas & grounded system prompt with prompt-injection guardrails)
- [x] Create `backend/verifier.py` (Deterministic, no-AI citation verifier checking file existence + verbatim code excerpt + line numbers + rejected citation logging)
- [x] Create `backend/catalogue.py` (Hand-checked Malaysian learning programmes, sample Malaysian JDs in EN/BM, sample SME offers, and underemployment role suggestions)
- [x] Create `backend/demo_cache.py` (Pre-verified cached demo cases for instant/offline demo reliability)
- [x] Create `backend/resume_builder.py` (Evidence-only ATS-friendly DOCX resume generator)
- [x] Create `backend/main.py` (FastAPI server: `/api/health`, `/api/demos`, `/api/audit`, `/api/audit-with-pdf`, `/api/passport/{id}`, `/api/resume/docx`, `/api/qr/{id}`)
- [x] Write and run `backend/tests/test_verifier.py` (`3 passed`)

## Phase 3: Frontend (`frontend/`) — Next.js + Tailwind CSS (UI/UX Pro Max)
- [x] Initialize Next.js App Router + TypeScript + Tailwind CSS + `lucide-react`
- [x] Create `frontend/src/types/audit.ts` and `frontend/src/hooks/useAudit.ts`
- [x] Build BuktiKerja UI components (`StatusChips.tsx`, `PassportView.tsx`, `page.tsx`, `passport/[id]/page.tsx`)
- [x] Run `tsc --noEmit` (passed with 0 errors)
- [ ] Verify `npm run build` completes cleanly
