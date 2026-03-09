"""
Sample borrower profiles with human-written narratives for demo.
"""
# ruff: noqa: E501

from app.models.schemas import BorrowerProfile, SampleProfile

SAMPLE_PROFILES = [
    SampleProfile(
        id="sample-001",
        description="Strong borrower - small business expansion loan",
        borrower=BorrowerProfile(
            name="Maria Thompson",
            annual_income=125000.00,
            total_debt=35000.00,
            credit_score=780,
            employment_years=8.0,
            collateral_type="Real Estate",
            collateral_value=450000.00,
            loan_amount_requested=200000.00,
            loan_purpose="Small business expansion",
            market_conditions="Stable economic growth with moderate interest rates. Small business lending conditions are favorable with increasing consumer confidence.",
        ),
        human_narrative="""**Character**

Maria Thompson presents an excellent credit profile with a credit score of 780, reflecting a strong history of financial responsibility and timely debt management. Her 8-year tenure at her current employer demonstrates professional stability and commitment. Review of her credit history reveals no delinquencies or adverse marks, indicating consistent and reliable financial behavior.

**Capacity**

The borrower demonstrates strong repayment capacity. With an annual income of $125,000.00 and total outstanding debt of $35,000.00, her debt-to-income ratio is approximately 28%, well within acceptable lending parameters. The requested loan of $200,000.00 for business expansion would increase her total obligations but remains manageable given her income trajectory and established business cash flows.

**Capital**

Ms. Thompson maintains a solid capital position. Her real estate holdings valued at $450,000.00 significantly exceed her current debt obligations, providing a substantial net worth cushion. This capital reserve demonstrates her ability to weather financial downturns and provides additional assurance of her commitment to the lending relationship.

**Collateral**

The borrower offers real estate valued at $450,000.00 as collateral for the requested $200,000.00 loan, resulting in a loan-to-value ratio of approximately 44.4%. This ratio is well within standard lending guidelines and provides significant equity cushion. Real estate represents a marketable and liquid asset class, enhancing the security of the credit facility.

**Conditions**

Current market conditions are favorable for this type of lending. Stable economic growth and moderate interest rates create a supportive environment for small business expansion. Consumer confidence trends support the borrower's business growth plans. The loan purpose aligns well with current economic conditions, and the borrower's industry sector shows positive growth indicators.""",
    ),
    SampleProfile(
        id="sample-002",
        description="Moderate risk borrower - home improvement loan",
        borrower=BorrowerProfile(
            name="James Rodriguez",
            annual_income=72000.00,
            total_debt=48000.00,
            credit_score=680,
            employment_years=3.5,
            collateral_type="Residential Property",
            collateral_value=280000.00,
            loan_amount_requested=75000.00,
            loan_purpose="Home improvement and renovation",
            market_conditions="Mixed economic signals with rising interest rates. Housing market showing signs of cooling but remains stable in most regions.",
        ),
        human_narrative="""**Character**

James Rodriguez presents a fair credit profile with a credit score of 680. While this score falls within acceptable lending parameters, it suggests some historical credit management challenges. His 3.5 years of employment at his current position indicates reasonable stability, though a longer track record would provide greater confidence. The borrower's overall character assessment is adequate with room for improvement.

**Capacity**

The borrower's repayment capacity requires careful evaluation. With annual income of $72,000.00 and total debt of $48,000.00, the debt-to-income ratio stands at approximately 66.7%, which is elevated. The addition of the requested $75,000.00 loan would further increase debt obligations. While income levels are sufficient for basic servicing, the overall debt burden warrants close monitoring and may require structured repayment terms.

**Capital**

Mr. Rodriguez's capital position is moderate. His residential property valued at $280,000.00 provides some equity, but the gap between asset value and total obligations (including the new loan request) narrows the available cushion. Additional liquid reserves or secondary assets would strengthen this assessment.

**Collateral**

The residential property valued at $280,000.00 serves as collateral for the $75,000.00 loan request, yielding a loan-to-value ratio of approximately 26.8% for this specific facility. However, when considering existing encumbrances on the property, the effective coverage ratio should be evaluated more closely. Residential property is generally a marketable asset, though current housing market conditions suggest potential valuation variability.

**Conditions**

Current economic conditions present mixed signals for this lending request. Rising interest rates may impact the borrower's variable-rate obligations and overall debt servicing costs. The housing market, while stable, shows cooling trends that could affect collateral values. The loan purpose of home improvement could enhance property value, partially mitigating market risks. Overall, conditions suggest proceeding with appropriate risk-adjusted terms.""",
    ),
    SampleProfile(
        id="sample-003",
        description="Higher risk borrower - debt consolidation",
        borrower=BorrowerProfile(
            name="David Chen",
            annual_income=55000.00,
            total_debt=62000.00,
            credit_score=610,
            employment_years=1.5,
            collateral_type="Vehicle",
            collateral_value=25000.00,
            loan_amount_requested=40000.00,
            loan_purpose="Debt consolidation",
            market_conditions="Economic uncertainty with potential recession indicators. Consumer credit defaults trending upward in several sectors.",
        ),
        human_narrative="""**Character**

David Chen's credit profile presents notable concerns with a credit score of 610, indicating a history of credit management difficulties. This below-average score suggests past delinquencies or adverse credit events that have impacted his creditworthiness. His relatively short employment tenure of 1.5 years at his current position adds uncertainty regarding income stability. The character assessment indicates elevated risk that requires careful consideration.

**Capacity**

The borrower's repayment capacity is significantly constrained. With annual income of $55,000.00 against total outstanding debt of $62,000.00, the debt-to-income ratio exceeds 112%, a concerning level that indicates the borrower's obligations surpass annual earnings. While the debt consolidation purpose aims to improve cash flow through potentially lower interest rates, the fundamental debt burden remains substantial. Rigorous analysis of monthly cash flows and expense management would be essential before proceeding.

**Capital**

Mr. Chen's capital position is limited. His primary asset is a vehicle valued at $25,000.00, which provides minimal cushion against his $62,000.00 in existing obligations. The lack of real estate or significant investment holdings reduces the available safety net. This limited capital base increases the institution's risk exposure and suggests the borrower has fewer resources to draw upon in the event of financial stress.

**Collateral**

The vehicle offered as collateral is valued at $25,000.00 against a requested loan of $40,000.00, resulting in a loan-to-value ratio of 160%. This ratio significantly exceeds standard collateral coverage requirements, leaving the facility materially under-secured. Vehicles are depreciating assets with limited secondary market liquidity compared to real estate. Additional collateral or credit enhancements would be necessary to adequately secure this facility.

**Conditions**

Current economic conditions amplify the risks associated with this lending request. Recession indicators and rising consumer credit defaults create an unfavorable backdrop for extending credit to higher-risk borrowers. The debt consolidation purpose, while potentially beneficial for cash flow management, does not reduce the borrower's total obligations. Given the economic headwinds and the borrower's financial profile, conditions suggest significant caution and potential declination or restructuring of the request.""",
    ),
]
