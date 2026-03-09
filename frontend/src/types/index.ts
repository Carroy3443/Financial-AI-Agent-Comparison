/**
 * TypeScript types for the Financial AI Agent Comparison system.
 */

export interface BorrowerProfile {
  name: string;
  annual_income: number;
  total_debt: number;
  credit_score: number;
  employment_years: number;
  collateral_type: string;
  collateral_value: number;
  loan_amount_requested: number;
  loan_purpose: string;
  market_conditions: string;
}

export interface GenerateRequest {
  borrower: BorrowerProfile;
  human_narrative?: string;
}

export interface CompareRequest {
  ai_narrative: string;
  human_narrative: string;
}

export interface ScoreBreakdown {
  semantic_similarity: number;
  sentiment_alignment: number;
  section_completeness: number;
  overall_score: number;
}

export interface SectionScore {
  section_name: string;
  ai_content: string;
  human_content: string;
  semantic_similarity: number;
  sentiment_alignment: number;
  present_in_ai: boolean;
  present_in_human: boolean;
}

export interface CompareResponse {
  ai_narrative: string;
  human_narrative: string;
  scores: ScoreBreakdown;
  section_scores: SectionScore[];
}

export interface GenerateResponse {
  ai_narrative: string;
  borrower_profile: BorrowerProfile;
  comparison?: CompareResponse;
}

export interface SampleProfile {
  id: string;
  borrower: BorrowerProfile;
  human_narrative: string;
  description: string;
}
