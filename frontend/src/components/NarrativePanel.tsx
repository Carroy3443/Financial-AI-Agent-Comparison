import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Bot, UserCheck } from "lucide-react";

interface NarrativePanelProps {
  title: string;
  narrative: string;
  type: "human" | "ai";
}

function parseNarrativeSections(narrative: string) {
  const sections: { heading: string; content: string }[] = [];
  const parts = narrative.split(/\*\*([^*]+)\*\*/);

  for (let i = 1; i < parts.length; i += 2) {
    const heading = parts[i].trim();
    const content = parts[i + 1]?.trim() || "";
    if (heading && content) {
      sections.push({ heading, content });
    }
  }

  if (sections.length === 0) {
    sections.push({ heading: "Analysis", content: narrative });
  }

  return sections;
}

export default function NarrativePanel({ title, narrative, type }: NarrativePanelProps) {
  const sections = parseNarrativeSections(narrative);
  const isAI = type === "ai";

  return (
    <Card className={`border shadow-sm h-full ${isAI ? "border-blue-200" : "border-emerald-200"}`}>
      <CardHeader className="pb-3">
        <CardTitle className="flex items-center gap-2 text-base">
          {isAI ? (
            <Bot className="h-5 w-5 text-blue-600" />
          ) : (
            <UserCheck className="h-5 w-5 text-emerald-600" />
          )}
          <span>{title}</span>
          <Badge
            variant="outline"
            className={
              isAI
                ? "bg-blue-50 text-blue-700 border-blue-200 ml-auto"
                : "bg-emerald-50 text-emerald-700 border-emerald-200 ml-auto"
            }
          >
            {isAI ? "AI Agent" : "Human Analyst"}
          </Badge>
        </CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        {sections.map((section, idx) => (
          <div key={idx}>
            <h4
              className={`text-sm font-semibold mb-1 ${
                isAI ? "text-blue-700" : "text-emerald-700"
              }`}
            >
              {section.heading}
            </h4>
            <p className="text-sm text-slate-700 leading-relaxed">{section.content}</p>
          </div>
        ))}
      </CardContent>
    </Card>
  );
}
