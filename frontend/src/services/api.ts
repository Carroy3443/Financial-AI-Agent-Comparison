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

const API_BASE_URL = import.meta.env.VITE_API_URL || "https://financial-ai-backend.fly.dev";

async function apiRequest<T>(
  endpoint: string,
  options?: RequestInit
): Promise<T> {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), 120_000);

  try {
    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
      headers: {
        "Content-Type": "application/json",
      },
      signal: controller.signal,
      ...options,
    });

    if (!response.ok) {
      const error = await response.json().catch(() => ({ detail: "Unknown error" }));
      throw new Error(error.detail || `API error: ${response.status}`);
    }

    return response.json();
  } catch (e) {
    if (e instanceof DOMException && e.name === "AbortError") {
      throw new Error("Request timed out. The server may be starting up — please try again in a moment.");
    }
    throw e;
  } finally {
    clearTimeout(timeoutId);
  }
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
