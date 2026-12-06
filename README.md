# BuktiKerja — Evidence-Backed Skills Passport for Malaysian Graduates

> **"Show, don't claim: an evidence-backed Skills Passport for Malaysian graduates."**

Built for the **ATOX × TAMAPUSC Malaysia AI Hackathon 2026** (Education, Skills & Employment Track).

## Architecture (Python FastAPI + Next.js)
- **Backend (`backend/`)**:
  - `main.py`: FastAPI server with strict GitHub URL validation (SSRF prevention), async GitHub Trees + Commits ingestion, in-memory PDF FYP/internship report parsing, and Gemini 2.5 Flash structured audit.
  - `verifier.py`: **Deterministic (no-AI) citation verifier** that checks every AI-proposed file path and verbatim code excerpt against the real repository tree and fetched source files, computes exact line numbers, pins GitHub links to a fixed commit SHA, and **openly logs rejected citations**.
  - `mymahir_schema.json`: Aligned with **TalentCorp's MyMahir ICT & AI Competency Framework** (`Technology`, `Specific`, `Basic` tiers).
  - `catalogue.py`: Hand-checked Malaysian learning programmes (*Jelajah AI MyMahir*, *AI untuk Rakyat*, *MCMC NADI*, *SKM via PPT*), sample EN/BM job descriptions, and sample SME micro-tasks.
  - `resume_builder.py`: Generates an evidence-only ATS-friendly `.docx` resume.
  - `demo_cache.py`: Pre-verified cached demo cases (`demo-ai-grad`, `demo-underemployment`) for instant offline/live demos.
- **Frontend (`frontend/`)**:
  - Next.js (App Router, TypeScript, Tailwind CSS) + `lucide-react`.
  - Bilingual EN / BM toggle & PDPA 2024 consent notice.
  - Results & Evidence dashboard leading with `Proven` / `Partial` / `Missing` counts, Trust Level chips (`Verified`, `Documented`, `Self-reported`), Underemployment Alert banner, Verifier Audit Log, Mock Technical Interview drawer, Gap Learning Path, and Shareable Public Passport (`/passport/[id]`) with QR code.

## Running Locally

### 1. Backend (FastAPI)
```bash
cd backend
cp .env.example .env   # Add GEMINI_API_KEY (optional for cached demos)
.\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000
```

### 2. Frontend (Next.js)
```bash
cd frontend
npm run dev
```
Open `http://localhost:3000`.
