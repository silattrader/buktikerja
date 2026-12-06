"use client";

import { useEffect, useState } from "react";
import {
  Check,
  Copy,
  FileUp,
  Github,
  Globe,
  Loader2,
  Play,
  ShieldCheck,
  Sparkles,
  X,
} from "lucide-react";
import { API_BASE, useAudit } from "@/hooks/useAudit";
import { PassportView } from "@/components/PassportView";

const COPY = {
  en: {
    tagline: "Show, don't claim: an evidence-backed Skills Passport for Malaysian graduates.",
    stat: "66.0% of Malaysian graduates aged <=24 work below their skill level (DOSM, 2024).",
    demoLabel: "Instant Cached Demos (Zero-wait, deterministic):",
    repoLabel: "Public GitHub Repository URL",
    pdfLabel: "Optional: FYP / Internship Report (PDF, max 10 MB, in-memory only)",
    jdLabel: "Target Malaysian Job Description (EN or BM)",
    consent:
      "I consent under PDPA 2024 to analyse this public GitHub repo and uploaded PDF in-memory (no MyKad/IC collected; untrusted text treated strictly as data).",
    submit: "Verify Skills & Build Passport",
    analyzing: "Fetching repo & verifying citations...",
  },
  bm: {
    tagline: "Tunjuk bukti, bukan sekadar dakwaan: Pasport Kemahiran berasaskan bukti untuk graduan Malaysia.",
    stat: "66.0% graduan Malaysia berumur <=24 bekerja di bawah tahap kemahiran mereka (DOSM, 2024).",
    demoLabel: "Demo Segera (Cache Terverifikasi):",
    repoLabel: "URL Repositori GitHub Awam",
    pdfLabel: "Pilihan: Laporan FYP / Latihan Industri (PDF, maks 10 MB, dalam memori sahaja)",
    jdLabel: "Iklan Jawatan Sasaran Malaysia (BM atau EN)",
    consent:
      "Saya bersetuju di bawah PDPA 2024 untuk menganalisis repo GitHub awam dan PDF ini dalam memori (tiada MyKad/IC dikumpul).",
    submit: "Sahkan Kemahiran & Bina Pasport",
    analyzing: "Mengambil repo & mengesahkan petikan...",
  },
};

export default function HomePage() {
  const {
    report,
    loading,
    error,
    sampleJds,
    smeOffers,
    loadCatalogue,
    loadDemo,
    runAudit,
    downloadResumeDocx,
  } = useAudit();

  const [lang, setLang] = useState<"en" | "bm">("en");
  const [githubUrl, setGithubUrl] = useState(
    "https://github.com/tiangolo/fastapi"
  );
  const [jobDescription, setJobDescription] = useState("");
  const [pdfFile, setPdfFile] = useState<File | null>(null);
  const [consent, setConsent] = useState(true);
  const [showShareModal, setShowShareModal] = useState(false);
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    loadCatalogue();
  }, [loadCatalogue]);

  useEffect(() => {
    if (sampleJds.length > 0 && !jobDescription) {
      setJobDescription(sampleJds[0].description);
    }
  }, [sampleJds, jobDescription]);

  const t = COPY[lang];

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    await runAudit(githubUrl, jobDescription, consent, pdfFile);
  };

  const shareUrl =
    typeof window !== "undefined" && report?.passport_id
      ? `${window.location.origin}/passport/${report.passport_id}`
      : "";

  const copyShareUrl = () => {
    if (!shareUrl) return;
    navigator.clipboard.writeText(shareUrl);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900">
      {/* Top Navbar */}
      <header className="sticky top-0 z-30 border-b border-slate-200 bg-white/90 backdrop-blur">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-4 py-3 sm:px-6">
          <div className="flex items-center gap-2.5">
            <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-slate-900 text-white">
              <ShieldCheck className="h-5 w-5 text-emerald-400" />
            </div>
            <div>
              <div className="flex items-center gap-2">
                <span className="text-base font-bold tracking-tight text-slate-900">
                  BuktiKerja
                </span>
                <span className="hidden rounded-full border border-emerald-200 bg-emerald-50 px-2 py-0.5 text-[10px] font-semibold text-emerald-800 sm:inline-block">
                  MyMahir + No-AI Verifier
                </span>
              </div>
              <p className="hidden text-xs text-slate-500 sm:block">
                {t.tagline}
              </p>
            </div>
          </div>

          <button
            type="button"
            onClick={() => setLang((prev) => (prev === "en" ? "bm" : "en"))}
            className="inline-flex items-center gap-1.5 rounded-xl border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-50"
          >
            <Globe className="h-3.5 w-3.5" />
            {lang === "en" ? "BM" : "EN"}
          </button>
        </div>
      </header>

      <main className="mx-auto max-w-6xl px-4 py-6 sm:px-6 sm:py-8 space-y-6">
        {/* Context & Quick Demo Bar */}
        <section className="rounded-2xl border border-slate-200 bg-white p-4 shadow-xs sm:p-5">
          <div className="flex flex-col gap-3 lg:flex-row lg:items-center lg:justify-between">
            <div className="text-xs font-medium text-slate-600">
              {t.stat}
            </div>
            <div className="flex flex-wrap items-center gap-2">
              <span className="text-xs font-semibold text-slate-800">
                {t.demoLabel}
              </span>
              <button
                type="button"
                onClick={() => loadDemo("demo-ai-grad")}
                disabled={loading}
                className="inline-flex items-center gap-1.5 rounded-xl border border-emerald-200 bg-emerald-50 px-3 py-1.5 text-xs font-semibold text-emerald-800 transition hover:bg-emerald-100 disabled:opacity-50"
              >
                <Play className="h-3.5 w-3.5" />
                AI Grad + Verifier Demo
              </button>
              <button
                type="button"
                onClick={() => loadDemo("demo-underemployment")}
                disabled={loading}
                className="inline-flex items-center gap-1.5 rounded-xl border border-amber-200 bg-amber-50 px-3 py-1.5 text-xs font-semibold text-amber-800 transition hover:bg-amber-100 disabled:opacity-50"
              >
                <Sparkles className="h-3.5 w-3.5" />
                Underemployment Alert Demo
              </button>
            </div>
          </div>
        </section>

        {/* Main Grid: Input Form + Passport Output */}
        <div className="grid gap-6 lg:grid-cols-12">
          {/* Left: Audit Input Panel */}
          <form
            onSubmit={handleSubmit}
            className="lg:col-span-4 space-y-4 rounded-2xl border border-slate-200 bg-white p-5 shadow-sm h-fit"
          >
            <div>
              <label className="block text-xs font-semibold text-slate-800">
                {t.repoLabel}
              </label>
              <div className="relative mt-1.5">
                <Github className="pointer-events-none absolute left-3 top-2.5 h-4 w-4 text-slate-400" />
                <input
                  type="url"
                  required
                  value={githubUrl}
                  onChange={(e) => setGithubUrl(e.target.value)}
                  placeholder="https://github.com/owner/repo"
                  className="w-full rounded-xl border border-slate-300 bg-white py-2 pl-9 pr-3 text-xs text-slate-900 focus:border-slate-900 focus:outline-none"
                />
              </div>
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-800">
                {t.pdfLabel}
              </label>
              <label className="mt-1.5 flex cursor-pointer items-center gap-2 rounded-xl border border-dashed border-slate-300 bg-slate-50 px-3 py-2.5 text-xs text-slate-600 hover:bg-slate-100">
                <FileUp className="h-4 w-4 shrink-0 text-slate-500" />
                <span className="truncate">
                  {pdfFile ? pdfFile.name : "Upload FYP / Internship PDF (optional)"}
                </span>
                <input
                  type="file"
                  accept="application/pdf"
                  className="hidden"
                  onChange={(e) => setPdfFile(e.target.files?.[0] || null)}
                />
              </label>
            </div>

            <div>
              <div className="flex items-center justify-between gap-2">
                <label className="block text-xs font-semibold text-slate-800">
                  {t.jdLabel}
                </label>
                {sampleJds.length > 0 && (
                  <select
                    aria-label="Sample Malaysian Job Description"
                    onChange={(e) => {
                      const found = sampleJds.find((j) => j.id === e.target.value);
                      if (found) setJobDescription(found.description);
                    }}
                    className="rounded-lg border border-slate-200 bg-slate-50 px-2 py-1 text-[11px] font-medium text-slate-700"
                  >
                    {sampleJds.map((jd) => (
                      <option key={jd.id} value={jd.id}>
                        Preset: {jd.title.slice(0, 28)}...
                      </option>
                    ))}
                  </select>
                )}
              </div>
              <textarea
                required
                rows={7}
                value={jobDescription}
                onChange={(e) => setJobDescription(e.target.value)}
                placeholder="Paste a Malaysian job description (English or Bahasa Melayu)..."
                className="mt-1.5 w-full rounded-xl border border-slate-300 bg-white p-3 text-xs leading-relaxed text-slate-900 focus:border-slate-900 focus:outline-none"
              />
            </div>

            <label className="flex items-start gap-2 rounded-xl bg-slate-50 p-3 text-[11px] leading-relaxed text-slate-600">
              <input
                type="checkbox"
                checked={consent}
                onChange={(e) => setConsent(e.target.checked)}
                className="mt-0.5 rounded border-slate-300"
              />
              <span>{t.consent}</span>
            </label>

            <button
              type="submit"
              disabled={loading || !consent}
              className="flex w-full items-center justify-center gap-2 rounded-xl bg-slate-900 px-4 py-2.5 text-xs font-semibold text-white shadow-xs transition hover:bg-slate-800 disabled:opacity-50"
            >
              {loading ? (
                <>
                  <Loader2 className="h-4 w-4 animate-spin" />
                  {t.analyzing}
                </>
              ) : (
                <>
                  <ShieldCheck className="h-4 w-4 text-emerald-400" />
                  {t.submit}
                </>
              )}
            </button>

            {error && (
              <div className="rounded-xl border border-amber-300 bg-amber-50 p-3 text-xs text-amber-900">
                <strong>Not analysed:</strong> {error}
              </div>
            )}
          </form>

          {/* Right: Passport Output Panel */}
          <div className="lg:col-span-8">
            {report ? (
              <PassportView
                report={report}
                smeOffers={smeOffers}
                onDownloadDocx={() => downloadResumeDocx(report)}
                onOpenShare={() => setShowShareModal(true)}
              />
            ) : (
              <div className="flex min-h-[420px] flex-col items-center justify-center rounded-2xl border border-dashed border-slate-300 bg-white p-8 text-center">
                <div className="flex h-12 w-12 items-center justify-center rounded-2xl bg-slate-100 text-slate-700">
                  <ShieldCheck className="h-6 w-6" />
                </div>
                <h2 className="mt-4 text-base font-bold text-slate-900">
                  Ready to Build Your Evidence-Backed Skills Passport
                </h2>
                <p className="mt-2 max-w-md text-xs leading-relaxed text-slate-600">
                  Paste a public GitHub repository and a Malaysian job ad on the
                  left, or click one of the <strong>Instant Cached Demos</strong>{" "}
                  above to inspect the deterministic citation verifier,
                  underemployment alert, and mock technical interview.
                </p>
              </div>
            )}
          </div>
        </div>
      </main>

      {/* Share + QR Modal */}
      {showShareModal && report?.passport_id && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/50 p-4">
          <div className="w-full max-w-md rounded-2xl border border-slate-200 bg-white p-6 shadow-xl space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-base font-bold text-slate-900">
                Share Read-Only Skills Passport
              </h3>
              <button
                type="button"
                onClick={() => setShowShareModal(false)}
                className="rounded-lg p-1 text-slate-500 hover:bg-slate-100"
              >
                <X className="h-4 w-4" />
              </button>
            </div>
            <p className="text-xs text-slate-600">
              Employers can inspect your verified code citations without signing
              in. Personal contact details are excluded.
            </p>
            <div className="flex justify-center rounded-xl border border-slate-200 bg-slate-50 p-4">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img
                src={`${API_BASE}/api/qr/${report.passport_id}?base_url=${encodeURIComponent(
                  typeof window !== "undefined" ? window.location.origin : "http://localhost:3000"
                )}`}
                alt="Skills Passport QR Code"
                className="h-44 w-44 rounded-lg bg-white p-2"
              />
            </div>
            <div className="flex items-center gap-2">
              <input
                type="text"
                readOnly
                value={shareUrl}
                className="w-full rounded-xl border border-slate-300 bg-slate-50 px-3 py-2 font-mono text-xs text-slate-700"
              />
              <button
                type="button"
                onClick={copyShareUrl}
                className="inline-flex shrink-0 items-center gap-1 rounded-xl bg-slate-900 px-3 py-2 text-xs font-semibold text-white"
              >
                {copied ? <Check className="h-3.5 w-3.5" /> : <Copy className="h-3.5 w-3.5" />}
                {copied ? "Copied" : "Copy"}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
