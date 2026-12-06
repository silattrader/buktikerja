import {
  CheckCircle2,
  Clock,
  FileText,
  HelpCircle,
  ShieldCheck,
  UserCheck,
} from "lucide-react";
import type { CompetencyStatus, TrustLevel } from "@/types/audit";

export function StatusChip({ status }: { status: CompetencyStatus }) {
  if (status === "Proven") {
    return (
      <span className="inline-flex items-center gap-1.5 rounded-full border border-emerald-200 bg-emerald-50 px-2.5 py-0.5 text-xs font-semibold text-emerald-800">
        <CheckCircle2 className="h-3.5 w-3.5 text-emerald-600" />
        Proven
      </span>
    );
  }
  if (status === "Partial") {
    return (
      <span className="inline-flex items-center gap-1.5 rounded-full border border-amber-200 bg-amber-50 px-2.5 py-0.5 text-xs font-semibold text-amber-800">
        <Clock className="h-3.5 w-3.5 text-amber-600" />
        Partial
      </span>
    );
  }
  return (
    <span className="inline-flex items-center gap-1.5 rounded-full border border-slate-200 bg-slate-100 px-2.5 py-0.5 text-xs font-semibold text-slate-700">
      <HelpCircle className="h-3.5 w-3.5 text-slate-500" />
      Missing (Gap Plan)
    </span>
  );
}

export function TrustChip({ level }: { level: TrustLevel }) {
  if (level === "Verified") {
    return (
      <span className="inline-flex items-center gap-1 rounded-md border border-emerald-200 bg-emerald-50/70 px-2 py-0.5 text-[11px] font-medium text-emerald-800">
        <ShieldCheck className="h-3 w-3 text-emerald-600" />
        Verified
      </span>
    );
  }
  if (level === "Documented") {
    return (
      <span className="inline-flex items-center gap-1 rounded-md border border-blue-200 bg-blue-50 px-2 py-0.5 text-[11px] font-medium text-blue-800">
        <FileText className="h-3 w-3 text-blue-600" />
        Documented
      </span>
    );
  }
  return (
    <span className="inline-flex items-center gap-1 rounded-md border border-slate-200 bg-slate-100 px-2 py-0.5 text-[11px] font-medium text-slate-600">
      <UserCheck className="h-3 w-3 text-slate-500" />
      Self-reported
    </span>
  );
}
