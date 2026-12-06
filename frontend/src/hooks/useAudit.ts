"use client";

import { useState, useCallback } from "react";
import type { AuditReport, SampleJD, SampleSMEOffer } from "@/types/audit";

export const API_BASE =
  process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export function useAudit() {
  const [report, setReport] = useState<AuditReport | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [sampleJds, setSampleJds] = useState<SampleJD[]>([]);
  const [smeOffers, setSmeOffers] = useState<SampleSMEOffer[]>([]);

  const loadCatalogue = useCallback(async () => {
    try {
      const res = await fetch(`${API_BASE}/api/catalogue`);
      if (!res.ok) return;
      const data = await res.json();
      setSampleJds(data.sample_jds || []);
      setSmeOffers(data.sample_sme_offers || []);
    } catch {
      // Fallback silently if backend not yet reachable
    }
  }, []);

  const loadDemo = useCallback(async (demoId: string) => {
    setLoading(true);
    setError(null);
    try {
      const res = await fetch(`${API_BASE}/api/demos/${demoId}`);
      if (!res.ok) {
        const err = await res.json().catch(() => ({}));
        throw new Error(err.detail || "Failed to load demo case.");
      }
      setReport(await res.json());
    } catch (e: unknown) {
      setError(e instanceof Error ? e.message : "Failed to load demo.");
    } finally {
      setLoading(false);
    }
  }, []);

  const runAudit = useCallback(
    async (
      githubUrl: string,
      jobDescription: string,
      consentAccepted: boolean,
      pdfFile?: File | null
    ) => {
      setLoading(true);
      setError(null);
      try {
        let res: Response;
        if (pdfFile) {
          const formData = new FormData();
          formData.append("github_url", githubUrl);
          formData.append("job_description", jobDescription);
          formData.append("consent_accepted", String(consentAccepted));
          formData.append("pdf_file", pdfFile);
          res = await fetch(`${API_BASE}/api/audit-with-pdf`, {
            method: "POST",
            body: formData,
          });
        } else {
          res = await fetch(`${API_BASE}/api/audit`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              github_url: githubUrl,
              job_description: jobDescription,
              consent_accepted: consentAccepted,
            }),
          });
        }
        if (!res.ok) {
          const err = await res.json().catch(() => ({}));
          throw new Error(err.detail || "Audit failed. Status: Not analysed.");
        }
        setReport(await res.json());
      } catch (e: unknown) {
        setError(
          e instanceof Error
            ? e.message
            : "Audit failed. Status: Not analysed."
        );
      } finally {
        setLoading(false);
      }
    },
    []
  );

  const downloadResumeDocx = useCallback(async (currentReport: AuditReport) => {
    const res = await fetch(`${API_BASE}/api/resume/docx`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(currentReport),
    });
    if (!res.ok) {
      throw new Error("Failed to generate DOCX resume.");
    }
    const blob = await res.blob();
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "BuktiKerja-Evidence-Resume.docx";
    document.body.appendChild(a);
    a.click();
    a.remove();
    window.URL.revokeObjectURL(url);
  }, []);

  return {
    report,
    loading,
    error,
    sampleJds,
    smeOffers,
    loadCatalogue,
    loadDemo,
    runAudit,
    downloadResumeDocx,
  };
}
