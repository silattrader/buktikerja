"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import { ArrowLeft, Loader2, ShieldCheck } from "lucide-react";
import { API_BASE } from "@/hooks/useAudit";
import type { AuditReport } from "@/types/audit";
import { PassportView } from "@/components/PassportView";

export default function PublicPassportPage() {
  const params = useParams<{ id: string }>();
  const [report, setReport] = useState<AuditReport | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (!params?.id) return;
    fetch(`${API_BASE}/api/passport/${params.id}`)
      .then(async (res) => {
        if (!res.ok) throw new Error("Skills Passport not found.");
        return res.json();
      })
      .then((data) => setReport(data))
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }, [params?.id]);

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900">
      <header className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-5xl items-center justify-between px-4 py-3">
          <div className="flex items-center gap-2">
            <ShieldCheck className="h-5 w-5 text-emerald-600" />
            <span className="text-sm font-bold">
              BuktiKerja — Verified Public Passport
            </span>
          </div>
          <Link
            href="/"
            className="inline-flex items-center gap-1 text-xs font-semibold text-slate-700 hover:text-slate-900"
          >
            <ArrowLeft className="h-3.5 w-3.5" />
            Audit another repo
          </Link>
        </div>
      </header>

      <main className="mx-auto max-w-5xl px-4 py-6">
        {loading && (
          <div className="flex items-center justify-center py-20 text-xs text-slate-600">
            <Loader2 className="mr-2 h-4 w-4 animate-spin" />
            Loading verified passport...
          </div>
        )}
        {error && (
          <div className="rounded-2xl border border-amber-200 bg-amber-50 p-6 text-center text-xs text-amber-900">
            {error}
          </div>
        )}
        {report && <PassportView report={report} readOnly />}
      </main>
    </div>
  );
}
