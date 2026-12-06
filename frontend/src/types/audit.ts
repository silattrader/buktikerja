export type TrustLevel = "Verified" | "Documented" | "Self-reported";
export type CompetencyStatus = "Proven" | "Partial" | "Missing";

export interface EvidenceCitation {
  file_path: string;
  code_excerpt: string;
  explanation: string;
  trust_level: TrustLevel;
  line_start?: number | null;
  line_end?: number | null;
  github_url?: string | null;
}

export interface RejectedCitation {
  mymahir_id: string;
  skill_name: string;
  file_path: string;
  code_excerpt: string;
  reason: string;
}

export interface VerifiedCompetency {
  mymahir_id: string;
  skill_name: string;
  tier: "Technology" | "Specific" | "Basic";
  proficiency_score: number;
  status: CompetencyStatus;
  trust_level: TrustLevel;
  jd_phrase?: string | null;
  citations: EvidenceCitation[];
}

export interface InterviewQuestion {
  target_file: string;
  question: string;
  what_good_looks_like: string;
}

export interface OwnershipSummary {
  total_commits_checked: number;
  unique_authors: string[];
  is_fork: boolean;
  commit_sha?: string | null;
}

export interface VerifierSummary {
  total_proposed: number;
  verified_count: number;
  documented_count: number;
  rejected_count: number;
}

export interface UnderemploymentAlert {
  is_underemployed: boolean;
  target_role_level: string;
  proven_level: string;
  reason: string;
  suggested_roles: string[];
}

export interface LearningPathItem {
  skill_name: string;
  programme_title: string;
  provider: string;
  cost: string;
  mini_project: string;
  url: string;
}

export interface AuditReport {
  repo_name: string;
  authenticity_score: number;
  authenticity_notes: string;
  jd_title: string;
  jd_level: "Low-Skilled" | "Semi-Skilled" | "Junior" | "Mid-Level";
  jd_match_percentage: number;
  competencies: VerifiedCompetency[];
  critical_gaps: string[];
  mock_interview_questions: InterviewQuestion[];
  passport_id?: string | null;
  verified_proven_count: number;
  partial_count: number;
  missing_count: number;
  verifier_summary: VerifierSummary;
  rejected_citations: RejectedCitation[];
  ownership: OwnershipSummary;
  underemployment_alert: UnderemploymentAlert;
  learning_paths: LearningPathItem[];
  is_cached_demo: boolean;
}

export interface SampleJD {
  id: string;
  title: string;
  language: string;
  level: string;
  description: string;
}

export interface SampleSMEOffer {
  id: string;
  company: string;
  role: string;
  stipend: string;
  required_skills: string[];
  is_sample: boolean;
}
