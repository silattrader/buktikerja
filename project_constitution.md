# BuktiKerja — Project Constitution (True North)

> **"Show, don't claim: an evidence-backed Skills Passport for Malaysian graduates."**

## 1. Mission & Problem Statement (v4, Employer-First, Tech Roles)

### The Problem
Malaysian SMEs hiring for junior tech roles – software, web, data, AI and cybersecurity – usually have no technical person to judge candidates. Non-technical HR post unrealistic job ads (e.g. "5 years' experience" for a junior role), screen on keywords and grades, and can't tell who can actually do the work – so they make costly wrong hires or miss good people.

### Why It Matters Now
- Employers say they value *"portfolios, projects, and internships as proof of abilities"* (Malaysian Employers Federation, 2024) – but CVs can't show that evidence, and code can now be copied or written by AI.
- AI and cybersecurity are national priorities: Malaysia has about **3,000 AI professionals against 30,000 needed** (head of the National AI Office, *The Star*, Apr 2026), and government job programmes now target AI and cyber security roles. These are exactly the roles non-technical HR find hardest to judge.
- Meanwhile, **66.0%** of Malaysian graduates aged 24 and under work in semi-skilled or low-skilled jobs below their skill level (DOSM Graduates Statistics 2024, Table 6j; **73.1%** for diploma holders ≤24), while graduate unemployment is only **3.2%**.

### Why Existing Tools Fall Short
Job boards rank CVs, coding tests ask for new work and cost hundreds of US\$ a month, and generic AI can invent evidence. None helps a non-technical SME recruiter trust a candidate's real work.

### Our Solution (One Line)
BuktiKerja lets a non-technical HR officer run a credible 15-minute technical screen: a realistic job ad with fair pay (DOSM data), cited evidence of the candidate's real work, and a check that the candidate understands their own work.

### Evidence by Role
- **Software / web / data**: code repos, project reports
- **AI**: notebooks, model code and project write-ups
- **Cybersecurity**: CTF results, security write-ups, tools on GitHub, verifiable certifications

Every claim cites its source; anything not really in the evidence is rejected.

### Who We Serve
- **Paying customers**: SMEs (and enterprise HR teams) hiring for tech roles
- **Talent side**: university students, fresh graduates and career switchers – free skills passport, paid extras

### Proof We're Collecting Tonight
- **Job-ad audit**: `X` of 20 real Malaysian junior tech ads (incl. AI and cyber) ask for experience a junior can't have
- **Blind HR test**: CVs alone vs BuktiKerja – who picks the best candidate, and how fast
- **SME survey**: how they judge tech hires today, and what they'd pay

> [!WARNING]
> Replace the `X` / results with real numbers before submission. Never submit placeholders.

## 2. Non-Negotiable Principles (True North)
1. **Zero Hallucination / Deterministic Verification**:
   - An AI proposes skill mappings and verbatim code excerpts, but **plain Python code (no AI)** deterministically verifies every citation:
     - The cited `file_path` must exist in the fetched repository tree.
     - The cited `code_excerpt` must exist verbatim (whitespace-normalized fallback tracked) in the fetched file content.
   - Any citation failing verification is **rejected** and **openly displayed** in the Verifier Audit Log with its rejection reason.
2. **Credibility Architecture (Trust Levels)**:
   - `Verified` (Green): Confirmed by independent commit-pinned code quote or issuer check.
   - `Documented` (Blue): Page-cited quote from an uploaded FYP or internship PDF report.
   - `Self-reported` (Grey): Unchecked claims — never counted alone as `Proven`.
   - **Never use Red for `Missing`**: Gaps are learning plans, not failures (always use neutral Slate/Grey with text labels).
3. **Malaysian Policy & Data Alignment**:
   - Aligned with **TalentCorp MyMahir ICT & AI Competency Framework** (`Technology`, `Specific`, `Basic` tiers) and **National AI Action Plan 2026–2030** (~700,000 workers reskilling).
   - Curated Malaysian learning paths (`Learn → Practise → Prove`): Jelajah AI MyMahir, AI untuk Rakyat, MCMC NADI hubs, SKM via PPT.
   - Only verified DOSM / Ministry / NAIO statistics are used; no fake partner logos or unverified claims.
4. **PDPA 2024 & Security Baseline**:
   - Bilingual EN/BM consent notice before analysis; zero MyKad/IC, race, religion, or biometric data collected.
   - Strict `https://github.com/<owner>/<repo>` URL validation (SSRF prevention).
   - Untrusted repo/PDF/JD text treated strictly as data (prompt-injection safe); never rendered as raw HTML.
   - Fail closed: errors show `Not analysed`, never `Proven`.
   - Zero hardcoded API keys or secrets.

## 3. Tech Stack (NEXUS Architecture)
- **Backend**: Python + FastAPI + Uvicorn + `httpx` + `google-genai` (`gemini-2.5-flash`) + `pydantic` + `pypdf` + `python-docx` + `qrcode`.
- **Frontend**: Next.js (App Router, TypeScript, Tailwind CSS) + `lucide-react` icons.
- **Design**: UI/UX Pro Max — high-trust editorial civic-tech aesthetic, WCAG AA contrast, responsive down to 375px, no emojis as UI icons.
