import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Separator } from "@/components/ui/separator";
import {
  User,
  DollarSign,
  Briefcase,
  CreditCard,
  Building,
  Target,
  TrendingUp,
} from "lucide-react";
import type { BorrowerProfile } from "@/types";

interface ApplicantCardProps {
  borrower: BorrowerProfile;
}

function getCreditBadge(score: number) {
  if (score >= 750) return { label: "Excellent", className: "bg-emerald-100 text-emerald-800 border-emerald-200" };
  if (score >= 700) return { label: "Good", className: "bg-blue-100 text-blue-800 border-blue-200" };
  if (score >= 650) return { label: "Fair", className: "bg-amber-100 text-amber-800 border-amber-200" };
  return { label: "Below Average", className: "bg-red-100 text-red-800 border-red-200" };
}

function formatCurrency(value: number) {
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
    minimumFractionDigits: 0,
    maximumFractionDigits: 0,
  }).format(value);
}

export default function ApplicantCard({ borrower }: ApplicantCardProps) {
  const creditBadge = getCreditBadge(borrower.credit_score);
  const dti = ((borrower.total_debt / borrower.annual_income) * 100).toFixed(1);
  const ltv = ((borrower.loan_amount_requested / borrower.collateral_value) * 100).toFixed(1);

  return (
    <Card className="border-slate-200 shadow-sm">
      <CardHeader className="pb-3">
        <div className="flex items-center justify-between">
          <CardTitle className="flex items-center gap-2 text-lg">
            <User className="h-5 w-5 text-slate-600" />
            {borrower.name}
          </CardTitle>
          <Badge variant="outline" className={creditBadge.className}>
            {borrower.credit_score} - {creditBadge.label}
          </Badge>
        </div>
      </CardHeader>
      <CardContent className="space-y-4">
        <div className="grid grid-cols-2 gap-4">
          <div className="flex items-start gap-2">
            <DollarSign className="h-4 w-4 text-slate-500 mt-0.5" />
            <div>
              <p className="text-xs text-slate-500 uppercase tracking-wide">Annual Income</p>
              <p className="text-sm font-semibold text-slate-800">
                {formatCurrency(borrower.annual_income)}
              </p>
            </div>
          </div>
          <div className="flex items-start gap-2">
            <CreditCard className="h-4 w-4 text-slate-500 mt-0.5" />
            <div>
              <p className="text-xs text-slate-500 uppercase tracking-wide">Total Debt</p>
              <p className="text-sm font-semibold text-slate-800">
                {formatCurrency(borrower.total_debt)}
              </p>
            </div>
          </div>
          <div className="flex items-start gap-2">
            <Briefcase className="h-4 w-4 text-slate-500 mt-0.5" />
            <div>
              <p className="text-xs text-slate-500 uppercase tracking-wide">Employment</p>
              <p className="text-sm font-semibold text-slate-800">
                {borrower.employment_years} years
              </p>
            </div>
          </div>
          <div className="flex items-start gap-2">
            <Target className="h-4 w-4 text-slate-500 mt-0.5" />
            <div>
              <p className="text-xs text-slate-500 uppercase tracking-wide">Loan Requested</p>
              <p className="text-sm font-semibold text-slate-800">
                {formatCurrency(borrower.loan_amount_requested)}
              </p>
            </div>
          </div>
        </div>

        <Separator />

        <div className="grid grid-cols-2 gap-4">
          <div className="flex items-start gap-2">
            <Building className="h-4 w-4 text-slate-500 mt-0.5" />
            <div>
              <p className="text-xs text-slate-500 uppercase tracking-wide">Collateral</p>
              <p className="text-sm font-semibold text-slate-800">{borrower.collateral_type}</p>
              <p className="text-xs text-slate-600">{formatCurrency(borrower.collateral_value)}</p>
            </div>
          </div>
          <div className="flex items-start gap-2">
            <TrendingUp className="h-4 w-4 text-slate-500 mt-0.5" />
            <div>
              <p className="text-xs text-slate-500 uppercase tracking-wide">Purpose</p>
              <p className="text-sm font-semibold text-slate-800">{borrower.loan_purpose}</p>
            </div>
          </div>
        </div>

        <Separator />

        <div className="flex gap-6 text-xs">
          <div>
            <span className="text-slate-500">DTI Ratio: </span>
            <span className={`font-semibold ${parseFloat(dti) > 50 ? "text-red-600" : parseFloat(dti) > 35 ? "text-amber-600" : "text-emerald-600"}`}>
              {dti}%
            </span>
          </div>
          <div>
            <span className="text-slate-500">LTV Ratio: </span>
            <span className={`font-semibold ${parseFloat(ltv) > 80 ? "text-red-600" : parseFloat(ltv) > 60 ? "text-amber-600" : "text-emerald-600"}`}>
              {ltv}%
            </span>
          </div>
        </div>

        <div className="rounded-md bg-slate-50 p-3">
          <p className="text-xs text-slate-500 uppercase tracking-wide mb-1">Market Conditions</p>
          <p className="text-xs text-slate-700">{borrower.market_conditions}</p>
        </div>
      </CardContent>
    </Card>
  );
}
