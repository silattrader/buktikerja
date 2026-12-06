"use client";

import { useState } from "react";
import {
  AlertTriangle,
  Award,
  BookOpen,
  Briefcase,
  ChevronDown,
  ChevronUp,
  Code2,
  Download,
  ExternalLink,
  GitBranch,
  MessageSquareCode,
  QrCode,
  ShieldAlert,
  ShieldCheck,
  Sparkles,
} from "lucide-react";
import type { AuditReport, SampleSMEOffer } from "@/types/audit";
import { StatusChip, TrustChip } from "./StatusChips";

interface PassportViewProps {
  report: AuditReport;
  smeOffers?: SampleSMEOffer[];
  readOnly?: boolean;
  onDownloadDocx?: () => void;
  onOpenShare?: () => void;
}

export function PassportView({
  report,
  smeOffers = [],
  readOnly = false,
  onDownloadDocx,
  onOpenShare,
}: PassportViewProps) {
  const [activeTab, setActiveTab] = useState<
    "evidence" | "verifier" | "interview" | "learning"
  >("evidence");
  const [expandedComp, setExpandedComp] = useState<Record<string, boolean>>({});
  const [openAnswers, setOpenAnswers] = useState<Record<number, boolean>>({});

  const toggleComp = (id: string) =>
    setExpandedComp((prev) => ({ ...prev, [id]: !prev[id] }));

  return (
    <div className="space-y-6">
      {/* Top Passport Header Card */}
      <section className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm sm:p-6">
        <div className="flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between">
          <div>
            <div className="flex flex-wrap items-center gap-2">
              <span className="inline-flex items-center gap-1.5 rounded-full bg-slate-900 px-3 py-1 text-xs font-semibold text-white">
                <ShieldCheck className="h-3.5 w-3.5 text-emerald-400" />
                BuktiKerja Skills Passport
              </span>
              {report.is_cached_demo && (
                <span className="rounded-full border border-blue-200 bg-blue-50 px-2.5 py-0.5 text-xs font-medium text-blue-800">
                  Cached Demo Case
                </span>
              )}
              <span className="rounded-full border border-slate-200 bg-slate-50 px-2.5 py-0.5 text-xs font-medium text-slate-600">
                TalentCorp MyMahir Aligned
              </span>
            </div>
            <h2 className="mt-3 text-xl font-bold tracking-tight text-slate-900 sm:text-2xl">
              {report.jd_title}
            </h2>
            <p className="mt-1 flex flex-wrap items-center gap-x-3 gap-y-1 text-sm text-slate-600">
              <span className="inline-flex items-center gap-1 font-mono text-xs text-slate-800">
                <GitBranch className="h-3.5 w-3.5 text-slate-500" />
                {report.repo_name}
              </span>
              <span>•</span>
              <span>
                {report.ownership.total_commits_checked} commits inspected
              </span>
              <span>•</span>
              <span>
                {report.ownership.is_fork ? "Forked Repo" : "Original Repo"}
              </span>
            </p>
          </div>

          {!readOnly && (
            <div className="flex flex-wrap gap-2">
              {onOpenShare && (
                <button
                  type="button"
                  onClick={onOpenShare}
                  className="inline-flex items-center gap-1.5 rounded-xl border border-slate-300 bg-white px-3.5 py-2 text-xs font-semibold text-slate-800 shadow-xs transition hover:bg-slate-50"
                >
                  <QrCode className="h-4 w-4 text-slate-700" />
                  Share + QR
                </button>
              )}
              {onDownloadDocx && (
                <button
                  type="button"
                  onClick={onDownloadDocx}
                  className="inline-flex items-center gap-1.5 rounded-xl bg-slate-900 px-3.5 py-2 text-xs font-semibold text-white shadow-xs transition hover:bg-slate-800"
                >
                  <Download className="h-4 w-4" />
                  Evidence Resume (.docx)
                </button>
              )}
            </div>
          )}
        </div>

        {/* Lead with Counts, Not Just One Match % */}
        <div className="mt-6 grid grid-cols-2 gap-3 sm:grid-cols-5">
          <div className="rounded-xl border border-emerald-200 bg-emerald-50/70 p-3.5">
            <div className="text-xs font-medium text-emerald-800">Proven</div>
            <div className="mt-1 text-2xl font-bold text-emerald-900">
              {report.verified_proven_count}
            </div>
            <div className="text-[11px] text-emerald-700">Code-verified</div>
          </div>

          <div className="rounded-xl border border-amber-200 bg-amber-50/70 p-3.5">
            <div className="text-xs font-medium text-amber-800">Partial</div>
            <div className="mt-1 text-2xl font-bold text-amber-900">
              {report.partial_count}
            </div>
            <div className="text-[11px] text-amber-700">Doc / README only</div>
          </div>

          <div className="rounded-xl border border-slate-200 bg-slate-100/80 p-3.5">
            <div className="text-xs font-medium text-slate-700">Missing</div>
            <div className="mt-1 text-2xl font-bold text-slate-900">
              {report.missing_count}
            </div>
            <div className="text-[11px] text-slate-600">Gap plan ready</div>
          </div>

          <div className="rounded-xl border border-slate-200 bg-white p-3.5">
            <div className="text-xs font-medium text-slate-600">
              Authenticity
            </div>
            <div className="mt-1 text-2xl font-bold text-slate-900">
              {report.authenticity_score}
              <span className="text-sm font-normal text-slate-500">/100</span>
            </div>
            <div className="text-[11px] text-slate-500">Commit history</div>
          </div>

          <div className="col-span-2 rounded-xl border border-slate-200 bg-white p-3.5 sm:col-span-1">
            <div className="text-xs font-medium text-slate-600">
              Verifier Gate
            </div>
            <div className="mt-1 text-2xl font-bold text-slate-900">
              {report.verifier_summary.verified_count +
                report.verifier_summary.documented_count}
              <span className="text-sm font-normal text-slate-500">
                /{report.verifier_summary.total_proposed}
              </span>
            </div>
            <div className="text-[11px] text-slate-500">
              {report.verifier_summary.rejected_count} rejected
            </div>
          </div>
        </div>

        <p className="mt-4 rounded-xl bg-slate-50 px-3.5 py-2.5 text-xs leading-relaxed text-slate-700">
          <strong className="font-semibold text-slate-900">
            Commit Authenticity Notes:
          </strong>{" "}
          {report.authenticity_notes}
        </p>
      </section>

      {/* Underemployment Warning Banner */}
      {report.underemployment_alert?.is_underemployed && (
        <section className="rounded-2xl border border-amber-300 bg-amber-50 p-5 shadow-sm">
          <div className="flex items-start gap-3">
            <AlertTriangle className="mt-0.5 h-5 w-5 shrink-0 text-amber-700" />
            <div className="space-y-2">
              <div className="flex flex-wrap items-center gap-2">
                <h3 className="text-sm font-bold text-amber-950">
                  Underemployment Alert — You Qualify Above This Role
                </h3>
                <span className="rounded-full bg-amber-200/80 px-2 py-0.5 text-[11px] font-semibold text-amber-900">
                  Proven: {report.underemployment_alert.proven_level}
                </span>
              </div>
              <p className="text-xs leading-relaxed text-amber-900">
                {report.underemployment_alert.reason}
              </p>
              {report.underemployment_alert.suggested_roles.length > 0 && (
                <div className="pt-1">
                  <div className="text-[11px] font-semibold uppercase tracking-wider text-amber-800">
                    Better-Matching Malaysian Roles:
                  </div>
                  <div className="mt-1.5 flex flex-wrap gap-2">
                    {report.underemployment_alert.suggested_roles.map((r) => (
                      <span
                        key={r}
                        className="inline-flex items-center gap-1 rounded-lg border border-amber-300 bg-white px-2.5 py-1 text-xs font-medium text-amber-950"
                      >
                        <Briefcase className="h-3.5 w-3.5 text-amber-700" />
                        {r}
                      </span>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
        </section>
      )}

      {/* Navigation Tabs */}
      <div className="flex flex-wrap gap-2 border-b border-slate-200 pb-3">
        <button
          type="button"
          onClick={() => setActiveTab("evidence")}
          className={`inline-flex items-center gap-1.5 rounded-xl px-3.5 py-2 text-xs font-semibold transition ${
            activeTab === "evidence"
              ? "bg-slate-900 text-white"
              : "bg-white text-slate-700 border border-slate-200 hover:bg-slate-50"
          }`}
        >
          <Code2 className="h-4 w-4" />
          Skills & Cited Evidence ({report.competencies.length})
        </button>

        <button
          type="button"
          onClick={() => setActiveTab("verifier")}
          className={`inline-flex items-center gap-1.5 rounded-xl px-3.5 py-2 text-xs font-semibold transition ${
            activeTab === "verifier"
              ? "bg-slate-900 text-white"
              : "bg-white text-slate-700 border border-slate-200 hover:bg-slate-50"
          }`}
        >
          <ShieldAlert className="h-4 w-4" />
          Verifier Audit Log ({report.verifier_summary.rejected_count} Rejected)
        </button>

        <button
          type="button"
          onClick={() => setActiveTab("interview")}
          className={`inline-flex items-center gap-1.5 rounded-xl px-3.5 py-2 text-xs font-semibold transition ${
            activeTab === "interview"
              ? "bg-slate-900 text-white"
              : "bg-white text-slate-700 border border-slate-200 hover:bg-slate-50"
          }`}
        >
          <MessageSquareCode className="h-4 w-4" />
          Mock Technical Interview ({report.mock_interview_questions.length})
        </button>

        <button
          type="button"
          onClick={() => setActiveTab("learning")}
          className={`inline-flex items-center gap-1.5 rounded-xl px-3.5 py-2 text-xs font-semibold transition ${
            activeTab === "learning"
              ? "bg-slate-900 text-white"
              : "bg-white text-slate-700 border border-slate-200 hover:bg-slate-50"
          }`}
        >
          <BookOpen className="h-4 w-4" />
          Gap Learning Path ({report.learning_paths.length})
        </button>
      </div>

      {/* Tab 1: Skills & Cited Evidence */}
      {activeTab === "evidence" && (
        <div className="space-y-3">
          {report.competencies.map((comp) => {
            const isOpen = expandedComp[comp.mymahir_id] ?? comp.status === "Proven";
            return (
              <div
                key={comp.mymahir_id}
                className="overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-xs"
              >
                <button
                  type="button"
                  onClick={() => toggleComp(comp.mymahir_id)}
                  className="flex w-full items-center justify-between gap-3 p-4 text-left transition hover:bg-slate-50/70"
                >
                  <div className="min-w-0 flex-1">
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="font-mono text-[11px] font-semibold text-slate-500">
                        {comp.mymahir_id}
                      </span>
                      <span className="rounded-md bg-slate-100 px-1.5 py-0.5 text-[11px] font-medium text-slate-600">
                        {comp.tier}
                      </span>
                      <StatusChip status={comp.status} />
                      <TrustChip level={comp.trust_level} />
                    </div>
                    <h4 className="mt-1.5 text-sm font-bold text-slate-900 sm:text-base">
                      {comp.skill_name}
                    </h4>
                    {comp.jd_phrase && (
                      <p className="mt-0.5 text-xs text-slate-500">
                        JD match: &ldquo;{comp.jd_phrase}&rdquo;
                      </p>
                    )}
                  </div>
                  <div className="flex items-center gap-3 shrink-0">
                    <div className="text-right">
                      <div className="text-sm font-bold text-slate-900">
                        {comp.proficiency_score}%
                      </div>
                      <div className="text-[11px] text-slate-500">
                        {comp.citations.length} proof
                        {comp.citations.length === 1 ? "" : "s"}
                      </div>
                    </div>
                    {isOpen ? (
                      <ChevronUp className="h-4 w-4 text-slate-400" />
                    ) : (
                      <ChevronDown className="h-4 w-4 text-slate-400" />
                    )}
                  </div>
                </button>

                {isOpen && (
                  <div className="border-t border-slate-100 bg-slate-50/60 p-4 space-y-3">
                    {comp.citations.length === 0 ? (
                      <p className="text-xs text-slate-600">
                        No verified code or document citations found. Check the{" "}
                        <strong>Gap Learning Path</strong> tab for a free
                        Malaysian course + mini-project to prove this skill.
                      </p>
                    ) : (
                      comp.citations.map((cit, idx) => (
                        <div
                          key={`${cit.file_path}-${idx}`}
                          className="rounded-xl border border-slate-200 bg-white p-3.5 space-y-2"
                        >
                          <div className="flex flex-wrap items-center justify-between gap-2">
                            <div className="flex items-center gap-2">
                              <span className="font-mono text-xs font-semibold text-slate-900">
                                {cit.file_path}
                                {cit.line_start
                                  ? ` (L${cit.line_start}${
                                      cit.line_end && cit.line_end !== cit.line_start
                                        ? `-L${cit.line_end}`
                                        : ""
                                    })`
                                  : ""}
                              </span>
                              <TrustChip level={cit.trust_level} />
                            </div>
                            {cit.github_url && (
                              <a
                                href={cit.github_url}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="inline-flex items-center gap-1 text-xs font-semibold text-emerald-700 hover:text-emerald-800 hover:underline"
                              >
                                View commit line
                                <ExternalLink className="h-3 w-3" />
                              </a>
                            )}
                          </div>
                          <pre className="overflow-x-auto rounded-lg bg-slate-900 p-3 font-mono text-xs leading-relaxed text-slate-100">
                            <code>{cit.code_excerpt}</code>
                          </pre>
                          <p className="text-xs text-slate-600">
                            {cit.explanation}
                          </p>
                        </div>
                      ))
                    )}
                  </div>
                )}
              </div>
            );
          })}
        </div>
      )}

      {/* Tab 2: Deterministic Verifier Audit Log */}
      {activeTab === "verifier" && (
        <div className="rounded-2xl border border-slate-200 bg-white p-5 space-y-4">
          <div>
            <h3 className="text-sm font-bold text-slate-900">
              Deterministic No-AI Citation Verifier Log
            </h3>
            <p className="mt-1 text-xs text-slate-600">
              Every AI-proposed citation is checked by plain Python code against
              the actual GitHub file tree and fetched source text before
              reaching your passport. Unverified claims are rejected and shown
              openly below.
            </p>
          </div>

          {report.rejected_citations.length === 0 ? (
            <div className="rounded-xl border border-emerald-200 bg-emerald-50 p-4 text-xs font-medium text-emerald-800">
              All {report.verifier_summary.total_proposed} AI-proposed citations
              passed deterministic verification with zero rejections.
            </div>
          ) : (
            <div className="space-y-3">
              {report.rejected_citations.map((rej, idx) => (
                <div
                  key={idx}
                  className="rounded-xl border border-amber-200 bg-amber-50/60 p-4 space-y-2"
                >
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <span className="text-xs font-bold text-slate-900">
                      {rej.skill_name} ({rej.mymahir_id})
                    </span>
                    <span className="rounded-md bg-amber-200/80 px-2 py-0.5 text-[11px] font-semibold text-amber-950">
                      Rejected by Verifier
                    </span>
                  </div>
                  <div className="font-mono text-xs text-slate-700">
                    Claimed file: {rej.file_path}
                  </div>
                  <pre className="overflow-x-auto rounded-lg bg-slate-900/90 p-2.5 font-mono text-xs text-slate-200">
                    <code>{rej.code_excerpt}</code>
                  </pre>
                  <p className="text-xs font-medium text-amber-900">
                    Reason: {rej.reason}
                  </p>
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* Tab 3: Mock Technical Interview */}
      {activeTab === "interview" && (
        <div className="space-y-3">
          {report.mock_interview_questions.map((q, idx) => {
            const open = !!openAnswers[idx];
            return (
              <div
                key={idx}
                className="rounded-2xl border border-slate-200 bg-white p-4 shadow-xs space-y-2"
              >
                <div className="flex items-center justify-between gap-2">
                  <span className="font-mono text-xs font-semibold text-emerald-700">
                    Target file: {q.target_file}
                  </span>
                  <span className="text-[11px] font-medium text-slate-500">
                    Question {idx + 1}
                  </span>
                </div>
                <p className="text-sm font-semibold text-slate-900">
                  {q.question}
                </p>
                <button
                  type="button"
                  onClick={() =>
                    setOpenAnswers((prev) => ({ ...prev, [idx]: !prev[idx] }))
                  }
                  className="text-xs font-semibold text-slate-700 underline hover:text-slate-900"
                >
                  {open ? "Hide what good looks like" : "Show what good looks like"}
                </button>
                {open && (
                  <div className="rounded-xl bg-slate-50 p-3 text-xs leading-relaxed text-slate-700">
                    <strong className="text-slate-900">
                      Strong answer covers:
                    </strong>{" "}
                    {q.what_good_looks_like}
                  </div>
                )}
              </div>
            );
          })}
        </div>
      )}

      {/* Tab 4: Gap Learning Path + Sample SME Offers */}
      {activeTab === "learning" && (
        <div className="space-y-6">
          <div className="space-y-3">
            <h3 className="text-sm font-bold text-slate-900">
              Learn → Practise → Prove (Curated Malaysian Programmes)
            </h3>
            {report.learning_paths.length === 0 ? (
              <div className="rounded-xl border border-emerald-200 bg-emerald-50 p-4 text-xs text-emerald-800">
                All audited MyMahir competencies are currently Proven!
              </div>
            ) : (
              report.learning_paths.map((lp) => (
                <div
                  key={lp.skill_name}
                  className="rounded-2xl border border-slate-200 bg-white p-4 space-y-2.5"
                >
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <span className="text-sm font-bold text-slate-900">
                      {lp.skill_name}
                    </span>
                    <span className="rounded-full bg-emerald-50 px-2.5 py-0.5 text-xs font-semibold text-emerald-800">
                      {lp.cost}
                    </span>
                  </div>
                  <div className="text-xs text-slate-600">
                    <strong>Learn:</strong> {lp.programme_title} ({lp.provider})
                  </div>
                  <div className="rounded-xl bg-slate-50 p-3 text-xs text-slate-700">
                    <strong>Practise & Prove (on your repo):</strong>{" "}
                    {lp.mini_project}
                  </div>
                  <a
                    href={lp.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-1 text-xs font-semibold text-slate-900 hover:underline"
                  >
                    Visit programme portal
                    <ExternalLink className="h-3 w-3" />
                  </a>
                </div>
              ))
            )}
          </div>

          {smeOffers.length > 0 && (
            <div className="space-y-3">
              <div className="flex items-center gap-2">
                <Sparkles className="h-4 w-4 text-slate-700" />
                <h3 className="text-sm font-bold text-slate-900">
                  BuktiKerja Connect — Sample SME Paid Micro-Tasks
                </h3>
                <span className="rounded-md bg-slate-100 px-2 py-0.5 text-[11px] font-medium text-slate-600">
                  Sample Data
                </span>
              </div>
              <div className="grid gap-3 sm:grid-cols-2">
                {smeOffers.map((offer) => (
                  <div
                    key={offer.id}
                    className="rounded-2xl border border-slate-200 bg-white p-4 space-y-1.5"
                  >
                    <div className="flex items-center gap-1.5 text-xs font-semibold text-slate-500">
                      <Award className="h-3.5 w-3.5" />
                      {offer.company}
                    </div>
                    <div className="text-sm font-bold text-slate-900">
                      {offer.role}
                    </div>
                    <div className="text-xs font-medium text-emerald-700">
                      {offer.stipend}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
