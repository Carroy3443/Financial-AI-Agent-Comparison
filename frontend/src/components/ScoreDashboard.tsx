import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Separator } from "@/components/ui/separator";
import { BarChart3, CheckCircle, XCircle, Brain, Search, FileText } from "lucide-react";
import type { ScoreBreakdown, SectionScore } from "@/types";

interface ScoreDashboardProps {
  scores: ScoreBreakdown;
  sectionScores: SectionScore[];
}

function getScoreColor(score: number) {
  if (score >= 0.8) return "text-emerald-600";
  if (score >= 0.5) return "text-blue-600";
  if (score >= 0.3) return "text-amber-600";
  return "text-red-600";
}

function getProgressColor(score: number) {
  if (score >= 0.8) return "bg-emerald-500";
  if (score >= 0.5) return "bg-blue-500";
  if (score >= 0.3) return "bg-amber-500";
  return "bg-red-500";
}

function getScoreLabel(score: number) {
  if (score >= 0.8) return "Strong";
  if (score >= 0.5) return "Moderate";
  if (score >= 0.3) return "Fair";
  return "Low";
}

function ScoreBar({
  label,
  score,
  description,
  icon,
}: {
  label: string;
  score: number;
  description: string;
  icon?: React.ReactNode;
}) {
  return (
    <div className="space-y-1.5">
      <div className="flex items-center justify-between">
        <div className="flex items-start gap-2">
          {icon && <span className="mt-0.5 shrink-0">{icon}</span>}
          <div>
            <p className="text-sm font-medium text-slate-700">{label}</p>
            <p className="text-xs text-slate-500">{description}</p>
          </div>
        </div>
        <div className="flex items-center gap-2 shrink-0">
          <span className={`text-sm font-bold ${getScoreColor(score)}`}>
            {(score * 100).toFixed(1)}%
          </span>
          <Badge variant="outline" className={`text-xs ${getScoreColor(score)} border-current`}>
            {getScoreLabel(score)}
          </Badge>
        </div>
      </div>
      <div className="relative h-2.5 w-full overflow-hidden rounded-full bg-slate-100">
        <div
          className={`h-full rounded-full transition-all duration-500 ${getProgressColor(score)}`}
          style={{ width: `${Math.max(score * 100, 2)}%` }}
        />
      </div>
    </div>
  );
}

export default function ScoreDashboard({ scores, sectionScores }: ScoreDashboardProps) {
  return (
    <Card className="border-slate-200 shadow-sm">
      <CardHeader className="pb-3">
        <CardTitle className="flex items-center gap-2 text-lg">
          <BarChart3 className="h-5 w-5 text-indigo-600" />
          AI vs Human Comparison Scores
          <Badge variant="outline" className="ml-auto text-xs bg-indigo-50 text-indigo-700 border-indigo-200">
            Phase 3 — Advanced NLP
          </Badge>
        </CardTitle>
      </CardHeader>
      <CardContent className="space-y-6">
        {/* Overall Score - Prominent */}
        <div className="rounded-lg bg-gradient-to-r from-indigo-50 to-blue-50 p-4 text-center">
          <p className="text-xs text-slate-500 uppercase tracking-wider mb-1">Overall Score</p>
          <p className={`text-4xl font-bold ${getScoreColor(scores.overall_score)}`}>
            {(scores.overall_score * 100).toFixed(1)}%
          </p>
          <p className="text-xs text-slate-500 mt-1">
            30% SBERT + 20% sentiment + 15% completeness + 20% BERTScore + 15% NER accuracy
          </p>
        </div>

        {/* Core Metrics */}
        <div className="space-y-4">
          <h4 className="text-xs font-semibold text-slate-500 uppercase tracking-wider">
            Core Scoring Metrics
          </h4>
          <ScoreBar
            label="Semantic Similarity (SBERT)"
            score={scores.semantic_similarity}
            description="Deep contextual meaning comparison using Sentence-Transformers"
            icon={<Brain className="h-4 w-4 text-purple-500" />}
          />
          <ScoreBar
            label="Sentiment Alignment (VADER)"
            score={scores.sentiment_alignment}
            description="Agreement on positive/negative/neutral tone of the analysis"
          />
          <ScoreBar
            label="Section Completeness"
            score={scores.section_completeness}
            description="Coverage of all 5 Cs of Credit sections"
          />
        </div>

        <Separator />

        {/* Advanced Phase 3 Metrics */}
        <div className="space-y-4">
          <h4 className="text-xs font-semibold text-slate-500 uppercase tracking-wider">
            Advanced Metrics (Phase 3)
          </h4>
          <ScoreBar
            label="BERTScore F1"
            score={scores.bert_score_f1}
            description="Token-level precision/recall using contextual BERT embeddings"
            icon={<FileText className="h-4 w-4 text-blue-500" />}
          />
          <div className="grid grid-cols-2 gap-4 ml-6">
            <div className="space-y-1">
              <div className="flex items-center justify-between">
                <p className="text-xs text-slate-500">Precision</p>
                <span className={`text-xs font-semibold ${getScoreColor(scores.bert_score_precision)}`}>
                  {(scores.bert_score_precision * 100).toFixed(1)}%
                </span>
              </div>
              <div className="relative h-1.5 w-full overflow-hidden rounded-full bg-slate-100">
                <div
                  className={`h-full rounded-full ${getProgressColor(scores.bert_score_precision)}`}
                  style={{ width: `${Math.max(scores.bert_score_precision * 100, 2)}%` }}
                />
              </div>
            </div>
            <div className="space-y-1">
              <div className="flex items-center justify-between">
                <p className="text-xs text-slate-500">Recall</p>
                <span className={`text-xs font-semibold ${getScoreColor(scores.bert_score_recall)}`}>
                  {(scores.bert_score_recall * 100).toFixed(1)}%
                </span>
              </div>
              <div className="relative h-1.5 w-full overflow-hidden rounded-full bg-slate-100">
                <div
                  className={`h-full rounded-full ${getProgressColor(scores.bert_score_recall)}`}
                  style={{ width: `${Math.max(scores.bert_score_recall * 100, 2)}%` }}
                />
              </div>
            </div>
          </div>
          <ScoreBar
            label="Factual Accuracy (NER)"
            score={scores.factual_accuracy}
            description="Financial entity extraction & validation via spaCy Named Entity Recognition"
            icon={<Search className="h-4 w-4 text-orange-500" />}
          />
        </div>

        <Separator />

        {/* Section-Level Breakdown */}
        <div>
          <h4 className="text-sm font-semibold text-slate-700 mb-3">
            Section-Level Breakdown (5 Cs of Credit)
          </h4>
          <div className="space-y-3">
            {sectionScores.map((section, idx) => (
              <div
                key={idx}
                className="flex items-center justify-between rounded-md border border-slate-100 bg-slate-50 px-3 py-2"
              >
                <div className="flex items-center gap-2">
                  {section.present_in_ai && section.present_in_human ? (
                    <CheckCircle className="h-4 w-4 text-emerald-500" />
                  ) : (
                    <XCircle className="h-4 w-4 text-red-500" />
                  )}
                  <span className="text-sm font-medium text-slate-700">
                    {section.section_name}
                  </span>
                </div>
                <div className="flex items-center gap-4 text-xs">
                  <div>
                    <span className="text-slate-500">SBERT: </span>
                    <span className={`font-semibold ${getScoreColor(section.semantic_similarity)}`}>
                      {(section.semantic_similarity * 100).toFixed(1)}%
                    </span>
                  </div>
                  <div>
                    <span className="text-slate-500">Sentiment: </span>
                    <span className={`font-semibold ${getScoreColor(section.sentiment_alignment)}`}>
                      {section.sentiment_alignment >= 0.8 ? "Aligned" : "Divergent"}
                    </span>
                  </div>
                  <div>
                    <span className="text-slate-500">BERT: </span>
                    <span className={`font-semibold ${getScoreColor(section.bert_score_f1)}`}>
                      {(section.bert_score_f1 * 100).toFixed(1)}%
                    </span>
                  </div>
                  <div>
                    <span className="text-slate-500">NER: </span>
                    <span className={`font-semibold ${getScoreColor(section.factual_accuracy)}`}>
                      {(section.factual_accuracy * 100).toFixed(1)}%
                    </span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </CardContent>
    </Card>
  );
}
