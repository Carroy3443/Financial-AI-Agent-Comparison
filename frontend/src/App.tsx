import { useState, useEffect } from "react";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { Separator } from "@/components/ui/separator";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Badge } from "@/components/ui/badge";
import { Loader2, ShieldCheck, Activity } from "lucide-react";
import ApplicantCard from "@/components/ApplicantCard";
import NarrativePanel from "@/components/NarrativePanel";
import ScoreDashboard from "@/components/ScoreDashboard";
import type { SampleProfile, GenerateResponse } from "@/types";
import { getSampleProfiles, generateNarrative } from "@/services/api";

export default function App() {
  const [samples, setSamples] = useState<SampleProfile[]>([]);
  const [selectedId, setSelectedId] = useState<string>("");
  const [result, setResult] = useState<GenerateResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [apiStatus, setApiStatus] = useState<"connected" | "disconnected" | "checking">("checking");

  // Load sample profiles on mount
  useEffect(() => {
    async function load() {
      try {
        setApiStatus("checking");
        const profiles = await getSampleProfiles();
        setSamples(profiles);
        setApiStatus("connected");
      } catch {
        setApiStatus("disconnected");
        setError("Cannot connect to backend API. Make sure the server is running.");
      }
    }
    load();
  }, []);

  const selectedSample = samples.find((s) => s.id === selectedId);

  async function handleAnalyze() {
    if (!selectedSample) return;
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const response = await generateNarrative({
        borrower: selectedSample.borrower,
        human_narrative: selectedSample.human_narrative,
      });
      setResult(response);
    } catch (e) {
      setError(e instanceof Error ? e.message : "An error occurred");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50">
      {/* Header */}
      <header className="border-b border-slate-200 bg-white/80 backdrop-blur-sm sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center gap-3">
              <ShieldCheck className="h-7 w-7 text-indigo-600" />
              <div>
                <h1 className="text-lg font-bold text-slate-900">
                  Financial AI Agent Comparison
                </h1>
                <p className="text-xs text-slate-500">
                  Credit Narrative Analysis — Phase 3: SBERT + BERTScore + NER
                </p>
              </div>
            </div>
            <div className="flex items-center gap-2">
              <div
                className={`h-2 w-2 rounded-full ${
                  apiStatus === "connected"
                    ? "bg-emerald-500"
                    : apiStatus === "checking"
                    ? "bg-amber-500 animate-pulse"
                    : "bg-red-500"
                }`}
              />
              <span className="text-xs text-slate-500">
                {apiStatus === "connected"
                  ? "API Connected"
                  : apiStatus === "checking"
                  ? "Connecting..."
                  : "Disconnected"}
              </span>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Controls Section */}
        <Card className="border-slate-200 shadow-sm mb-8">
          <CardContent className="pt-6">
            <div className="flex flex-col sm:flex-row items-start sm:items-end gap-4">
              <div className="flex-1 w-full sm:w-auto">
                <label className="text-sm font-medium text-slate-700 mb-2 block">
                  Select Credit Applicant
                </label>
                <Select value={selectedId} onValueChange={setSelectedId}>
                  <SelectTrigger className="w-full sm:w-96">
                    <SelectValue placeholder="Choose a sample borrower profile..." />
                  </SelectTrigger>
                  <SelectContent>
                    {samples.map((sample) => (
                      <SelectItem key={sample.id} value={sample.id}>
                        <div className="flex items-center gap-2">
                          <span className="font-medium">{sample.borrower.name}</span>
                          {sample.profile_type === "lay_person" && (
                            <Badge variant="outline" className="text-[10px] px-1.5 py-0 bg-amber-50 text-amber-700 border-amber-200">
                              Lay-Person
                            </Badge>
                          )}
                          <span className="text-xs text-slate-500">
                            — {sample.description}
                          </span>
                        </div>
                      </SelectItem>
                    ))}
                  </SelectContent>
                </Select>
              </div>
              <Button
                onClick={handleAnalyze}
                disabled={!selectedId || loading}
                className="bg-indigo-600 hover:bg-indigo-700 text-white px-6"
              >
                {loading ? (
                  <>
                    <Loader2 className="h-4 w-4 mr-2 animate-spin" />
                    Analyzing...
                  </>
                ) : (
                  <>
                    <Activity className="h-4 w-4 mr-2" />
                    Run Analysis
                  </>
                )}
              </Button>
            </div>

            {/* Profile type callout for lay-person profiles */}
            {selectedSample?.profile_type === "lay_person" && (
              <div className="mt-4 rounded-md bg-amber-50 border border-amber-200 p-3">
                <p className="text-sm text-amber-800 font-medium">Lay-Person Narrative</p>
                <p className="text-xs text-amber-700 mt-1">
                  This profile uses a human narrative written by a non-expert — it may contain
                  informal language, typos, simplified financial reasoning, or ESL phrasing.
                  The AI is compared against this non-professional baseline to test robustness.
                </p>
              </div>
            )}

            {error && (
              <div className="mt-4 rounded-md bg-red-50 border border-red-200 p-3">
                <p className="text-sm text-red-700">{error}</p>
              </div>
            )}
          </CardContent>
        </Card>

        {/* Applicant Data */}
        {selectedSample && (
          <div className="mb-8">
            <div className="flex items-center gap-3 mb-3">
              <h2 className="text-sm font-semibold text-slate-500 uppercase tracking-wider">
                Applicant Profile
              </h2>
              {selectedSample.profile_type === "lay_person" ? (
                <Badge variant="outline" className="text-xs bg-amber-50 text-amber-700 border-amber-200">
                  Lay-Person Narrative
                </Badge>
              ) : (
                <Badge variant="outline" className="text-xs bg-emerald-50 text-emerald-700 border-emerald-200">
                  Professional Analyst
                </Badge>
              )}
            </div>
            <ApplicantCard borrower={selectedSample.borrower} />
          </div>
        )}

        {/* Results Section */}
        {result && result.comparison && (
          <div className="space-y-8">
            <Separator />

            {/* Score Dashboard */}
            <div>
              <h2 className="text-sm font-semibold text-slate-500 uppercase tracking-wider mb-3">
                Comparison Results
              </h2>
              <ScoreDashboard
                scores={result.comparison.scores}
                sectionScores={result.comparison.section_scores}
              />
            </div>

            {/* Side-by-Side Narratives */}
            <div>
              <h2 className="text-sm font-semibold text-slate-500 uppercase tracking-wider mb-3">
                Credit Narratives
              </h2>

              {/* Desktop: Side by Side */}
              <div className="hidden lg:grid lg:grid-cols-2 gap-6">
                <NarrativePanel
                  title="Human Analyst Narrative"
                  narrative={result.comparison.human_narrative}
                  type="human"
                />
                <NarrativePanel
                  title="AI Agent Narrative"
                  narrative={result.comparison.ai_narrative}
                  type="ai"
                />
              </div>

              {/* Mobile: Tabs */}
              <div className="lg:hidden">
                <Tabs defaultValue="human">
                  <TabsList className="w-full">
                    <TabsTrigger value="human" className="flex-1">
                      Human Analyst
                    </TabsTrigger>
                    <TabsTrigger value="ai" className="flex-1">
                      AI Agent
                    </TabsTrigger>
                  </TabsList>
                  <TabsContent value="human" className="mt-4">
                    <NarrativePanel
                      title="Human Analyst Narrative"
                      narrative={result.comparison.human_narrative}
                      type="human"
                    />
                  </TabsContent>
                  <TabsContent value="ai" className="mt-4">
                    <NarrativePanel
                      title="AI Agent Narrative"
                      narrative={result.comparison.ai_narrative}
                      type="ai"
                    />
                  </TabsContent>
                </Tabs>
              </div>
            </div>

            {/* Section Detail Comparison */}
            <div>
              <h2 className="text-sm font-semibold text-slate-500 uppercase tracking-wider mb-3">
                Section-by-Section Comparison
              </h2>
              <div className="space-y-4">
                {result.comparison.section_scores.map((section, idx) => (
                  <Card key={idx} className="border-slate-200 shadow-sm">
                    <CardContent className="pt-5">
                      <div className="flex items-center justify-between mb-3">
                        <h3 className="text-base font-semibold text-slate-800">
                          {section.section_name}
                        </h3>
                        <div className="flex items-center gap-2 flex-wrap justify-end">
                          <Badge
                            variant="outline"
                            className={`text-xs ${
                              section.semantic_similarity >= 0.5
                                ? "bg-emerald-50 text-emerald-700 border-emerald-200"
                                : section.semantic_similarity >= 0.3
                                ? "bg-amber-50 text-amber-700 border-amber-200"
                                : "bg-red-50 text-red-700 border-red-200"
                            }`}
                          >
                            SBERT: {(section.semantic_similarity * 100).toFixed(1)}%
                          </Badge>
                          <Badge
                            variant="outline"
                            className={`text-xs ${
                              section.sentiment_alignment >= 0.8
                                ? "bg-emerald-50 text-emerald-700 border-emerald-200"
                                : "bg-red-50 text-red-700 border-red-200"
                            }`}
                          >
                            Sentiment: {section.sentiment_alignment >= 0.8 ? "Aligned" : "Divergent"}
                          </Badge>
                          <Badge
                            variant="outline"
                            className={`text-xs ${
                              section.bert_score_f1 >= 0.8
                                ? "bg-emerald-50 text-emerald-700 border-emerald-200"
                                : section.bert_score_f1 >= 0.5
                                ? "bg-blue-50 text-blue-700 border-blue-200"
                                : "bg-amber-50 text-amber-700 border-amber-200"
                            }`}
                          >
                            BERT: {(section.bert_score_f1 * 100).toFixed(1)}%
                          </Badge>
                          <Badge
                            variant="outline"
                            className={`text-xs ${
                              section.factual_accuracy >= 0.8
                                ? "bg-emerald-50 text-emerald-700 border-emerald-200"
                                : section.factual_accuracy >= 0.5
                                ? "bg-amber-50 text-amber-700 border-amber-200"
                                : "bg-red-50 text-red-700 border-red-200"
                            }`}
                          >
                            NER: {(section.factual_accuracy * 100).toFixed(1)}%
                          </Badge>
                        </div>
                      </div>
                      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
                        <div className="rounded-md bg-emerald-50 border border-emerald-100 p-3">
                          <p className="text-xs font-semibold text-emerald-700 mb-1 uppercase tracking-wider">
                            Human Analyst
                          </p>
                          <p className="text-sm text-slate-700 leading-relaxed">
                            {section.human_content}
                          </p>
                        </div>
                        <div className="rounded-md bg-blue-50 border border-blue-100 p-3">
                          <p className="text-xs font-semibold text-blue-700 mb-1 uppercase tracking-wider">
                            AI Agent
                          </p>
                          <p className="text-sm text-slate-700 leading-relaxed">
                            {section.ai_content}
                          </p>
                        </div>
                      </div>
                    </CardContent>
                  </Card>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* Empty State */}
        {!result && !loading && selectedSample && (
          <div className="text-center py-12 text-slate-500">
            <Activity className="h-12 w-12 mx-auto mb-3 text-slate-300" />
            <p className="text-lg font-medium">Ready to Analyze</p>
            <p className="text-sm">
              Click &quot;Run Analysis&quot; to generate an AI credit narrative and compare it with the
              human analyst&apos;s assessment.
            </p>
          </div>
        )}

        {!selectedSample && !loading && (
          <div className="text-center py-16 text-slate-500">
            <ShieldCheck className="h-16 w-16 mx-auto mb-4 text-slate-200" />
            <p className="text-xl font-medium text-slate-600">
              Credit Worthiness Analysis
            </p>
            <p className="text-sm mt-2 max-w-md mx-auto">
              Select a borrower profile above to view their financial data, then run an
              analysis to compare AI-generated and human analyst credit narratives.
            </p>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="border-t border-slate-200 bg-white mt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <p className="text-xs text-center text-slate-400">
            AIML 4970 Capstone Project — Financial AI Agent Comparison — Phase 3: SBERT + BERTScore + spaCy NER —
            Carlos Arroyo Sandoval — University of Nebraska Omaha
          </p>
        </div>
      </footer>
    </div>
  );
}
