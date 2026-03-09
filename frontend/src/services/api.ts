/**
 * API client for the Financial AI Agent Comparison backend.
 */

import type {
  GenerateRequest,
  GenerateResponse,
  CompareRequest,
  CompareResponse,
  SampleProfile,
} from "../types";

const API_BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

async function apiRequest<T>(
  endpoint: string,
  options?: RequestInit
): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    headers: {
      "Content-Type": "application/json",
    },
    ...options,
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: "Unknown error" }));
    throw new Error(error.detail || `API error: ${response.status}`);
  }

  return response.json();
}

export async function generateNarrative(
  request: GenerateRequest
): Promise<GenerateResponse> {
  return apiRequest<GenerateResponse>("/api/generate", {
    method: "POST",
    body: JSON.stringify(request),
  });
}

export async function compareNarratives(
  request: CompareRequest
): Promise<CompareResponse> {
  return apiRequest<CompareResponse>("/api/compare", {
    method: "POST",
    body: JSON.stringify(request),
  });
}

export async function getSampleProfiles(): Promise<SampleProfile[]> {
  return apiRequest<SampleProfile[]>("/api/samples");
}

export async function getSampleProfile(id: string): Promise<SampleProfile> {
  return apiRequest<SampleProfile>(`/api/samples/${id}`);
}

export async function healthCheck(): Promise<{ status: string; version: string }> {
  return apiRequest<{ status: string; version: string }>("/api/health");
}
