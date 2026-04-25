"""
Sample borrower profiles with human-written narratives for demo.
Includes 12 diverse profiles spanning strong, moderate, and high-risk categories
across various loan types and borrower demographics.
"""
# ruff: noqa: E501

from app.models.schemas import BorrowerProfile, SampleProfile

SAMPLE_PROFILES = [
    # ── Profile 1: Strong borrower ──────────────────────────────────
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
    # ── Profile 2: Moderate risk borrower ───────────────────────────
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
    # ── Profile 3: Higher risk borrower ─────────────────────────────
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
    # ── Profile 4: Excellent borrower - commercial real estate ──────
    SampleProfile(
        id="sample-004",
        description="Excellent borrower - commercial real estate acquisition",
        borrower=BorrowerProfile(
            name="Sarah Patel",
            annual_income=210000.00,
            total_debt=95000.00,
            credit_score=810,
            employment_years=15.0,
            collateral_type="Commercial Real Estate",
            collateral_value=1200000.00,
            loan_amount_requested=750000.00,
            loan_purpose="Commercial property acquisition",
            market_conditions="Strong commercial real estate market with stable cap rates. Office and retail vacancy rates declining in target market area.",
        ),
        human_narrative="""**Character**

Sarah Patel demonstrates an exceptional credit profile with an 810 credit score, placing her in the top tier of borrowers. Her 15-year employment tenure reflects outstanding professional stability and career progression. Comprehensive credit bureau review reveals a flawless payment history across all tradelines, with no derogatory marks, collections, or public records. This borrower represents the highest standard of creditworthiness.

**Capacity**

The borrower exhibits excellent repayment capacity. Annual income of $210,000.00 against total debt of $95,000.00 yields a debt-to-income ratio of approximately 45.2%, which is within manageable parameters for a borrower of this income level. The requested $750,000.00 commercial property loan will be partially serviced by projected rental income from the acquired property, further strengthening the repayment position. Analysis of the borrower's cash flow history confirms consistent surplus available for debt service.

**Capital**

Ms. Patel maintains a robust capital position. Her existing commercial real estate portfolio valued at $1,200,000.00 provides a substantial asset base well in excess of her total liabilities. The significant gap between assets and obligations indicates strong accumulated wealth and financial discipline. This capital reserve provides exceptional protection for the institution and confirms the borrower's long-term financial stability.

**Collateral**

The commercial real estate offered as collateral is valued at $1,200,000.00 for a $750,000.00 loan request, producing a loan-to-value ratio of 62.5%. This LTV is well within acceptable parameters for commercial real estate financing and provides a meaningful equity cushion. Commercial property in the target market area has demonstrated stable valuations and strong tenant demand, enhancing the quality of the collateral position. Professional appraisal confirms market-rate valuation.

**Conditions**

Market conditions strongly support this lending request. The commercial real estate sector in the target area is experiencing declining vacancy rates and stable capitalization rates, indicating healthy investor and tenant demand. The borrower's acquisition strategy aligns with favorable market dynamics. Interest rate environment, while higher than historical lows, remains manageable given the property's projected income stream. Overall conditions present a favorable lending environment for this caliber of borrower and asset class.""",
    ),
    # ── Profile 5: First-time homebuyer ─────────────────────────────
    SampleProfile(
        id="sample-005",
        description="First-time homebuyer - residential mortgage",
        borrower=BorrowerProfile(
            name="Tyler Washington",
            annual_income=65000.00,
            total_debt=22000.00,
            credit_score=720,
            employment_years=4.0,
            collateral_type="Residential Property",
            collateral_value=320000.00,
            loan_amount_requested=256000.00,
            loan_purpose="First home purchase",
            market_conditions="Moderating housing market with gradually declining mortgage rates. First-time buyer incentives available in several state programs.",
        ),
        human_narrative="""**Character**

Tyler Washington presents a solid credit profile with a 720 credit score, indicating responsible credit management and a positive payment history. His 4 years of continuous employment demonstrates emerging career stability. While the borrower has limited credit history depth compared to more seasoned applicants, the accounts on file show consistent on-time payments and prudent credit utilization. Overall character assessment is favorable for a first-time homebuyer.

**Capacity**

The borrower shows adequate repayment capacity for the requested mortgage. With an annual income of $65,000.00 and existing debt of $22,000.00, the current debt-to-income ratio is approximately 33.8%. The addition of the $256,000.00 mortgage with estimated monthly payments would bring total housing-plus-debt obligations to a level that requires careful analysis but appears serviceable. Income stability over the past four years and potential for career growth support the capacity assessment.

**Capital**

Mr. Washington's capital position is modest but appropriate for a first-time buyer. The down payment of approximately $64,000.00 (20% of purchase price) indicates disciplined savings behavior and commitment to the investment. While liquid reserves beyond the down payment may be limited, the willingness and ability to accumulate a meaningful down payment is a positive indicator. Additional reserves for closing costs and an emergency fund should be verified.

**Collateral**

The residential property to be purchased is valued at $320,000.00 with a requested loan of $256,000.00, resulting in a loan-to-value ratio of 80%. This LTV is at the threshold for conventional financing without private mortgage insurance. The property type is standard residential, representing a marketable asset class with established secondary market liquidity. An independent appraisal should confirm the purchase price reflects fair market value in the current environment.

**Conditions**

Current market conditions offer a reasonably favorable environment for first-time homebuyers. Gradually declining mortgage rates improve affordability and reduce long-term interest costs. State and federal first-time buyer programs may provide additional benefits. The moderating housing market reduces the risk of overpaying at a market peak. However, the borrower should be aware that property values may experience modest fluctuations in the near term.""",
    ),
    # ── Profile 6: Self-employed contractor ─────────────────────────
    SampleProfile(
        id="sample-006",
        description="Self-employed contractor - equipment financing",
        borrower=BorrowerProfile(
            name="Robert Kim",
            annual_income=98000.00,
            total_debt=41000.00,
            credit_score=710,
            employment_years=6.0,
            collateral_type="Heavy Equipment",
            collateral_value=180000.00,
            loan_amount_requested=120000.00,
            loan_purpose="Construction equipment purchase",
            market_conditions="Construction sector showing steady growth. Infrastructure spending bills increasing demand for construction services in the region.",
        ),
        human_narrative="""**Character**

Robert Kim demonstrates a good credit profile with a 710 credit score, reflecting generally responsible financial management. As a self-employed contractor for 6 years, he has established a track record in the construction industry, though self-employment introduces income variability that is inherent to the profession. Credit history review shows consistent payment patterns with no significant derogatory marks. The borrower's character is assessed as satisfactory with the standard considerations applicable to self-employed individuals.

**Capacity**

Assessment of repayment capacity requires nuanced evaluation given the borrower's self-employment status. Reported annual income of $98,000.00 against total debt of $41,000.00 yields a debt-to-income ratio of approximately 41.8%. However, self-employed income can fluctuate seasonally and with economic cycles. Review of two years of tax returns and business financial statements would be necessary to confirm income stability. The requested $120,000.00 equipment loan should generate additional revenue capacity, as the equipment is directly tied to income production.

**Capital**

Mr. Kim's capital position is adequate. His heavy equipment assets valued at $180,000.00 represent both business tools and collateral value. The nature of these assets as income-producing equipment adds functional value beyond their liquidation worth. Business retained earnings and personal savings should be evaluated to determine the depth of financial reserves available to service obligations during potential slow periods.

**Collateral**

The heavy equipment offered as collateral is valued at $180,000.00 for a $120,000.00 loan request, producing a loan-to-value ratio of approximately 66.7%. This provides reasonable coverage for equipment financing. Heavy construction equipment is a specialized asset class with a more limited secondary market compared to real estate, though demand for quality used equipment remains steady in the current construction environment. Depreciation schedules should be factored into the long-term collateral coverage analysis.

**Conditions**

Current market conditions support this lending request. The construction sector is experiencing steady growth driven by both public infrastructure spending and private development activity. Regional demand for construction services is strong, which bodes well for the borrower's business pipeline and revenue generation. The equipment purchase directly supports the borrower's capacity to take on larger projects and increase earnings. Industry outlook over the loan term appears favorable.""",
    ),
    # ── Profile 7: Recent graduate - auto loan ──────────────────────
    SampleProfile(
        id="sample-007",
        description="Recent graduate - auto loan with thin credit file",
        borrower=BorrowerProfile(
            name="Ashley Nguyen",
            annual_income=52000.00,
            total_debt=28000.00,
            credit_score=660,
            employment_years=1.0,
            collateral_type="Vehicle",
            collateral_value=32000.00,
            loan_amount_requested=28000.00,
            loan_purpose="New vehicle purchase",
            market_conditions="Auto lending rates stabilizing after recent increases. New vehicle inventory improving with dealer incentive programs becoming more common.",
        ),
        human_narrative="""**Character**

Ashley Nguyen presents a developing credit profile with a 660 credit score. As a recent graduate with approximately one year of professional employment, her credit history is relatively thin but shows no negative marks. The limited depth of her credit file makes it difficult to fully assess long-term financial behavior patterns. Student loan payment history, if applicable, would provide additional insight into her repayment discipline. Overall, character assessment is cautiously favorable given the early career stage.

**Capacity**

The borrower's repayment capacity is adequate but tight. Annual income of $52,000.00 against existing debt of $28,000.00 places the debt-to-income ratio at approximately 53.8%. Adding the requested $28,000.00 auto loan would further elevate total obligations. As an early-career professional, income growth potential exists but is not yet demonstrated. Monthly cash flow analysis should confirm the borrower can comfortably manage the additional auto payment alongside existing obligations and living expenses.

**Capital**

Ms. Nguyen's capital position is limited, which is typical for recent graduates entering the workforce. Her primary planned asset is the vehicle to be purchased. Limited savings history and absence of real estate or investment holdings are consistent with her career stage but do reduce the available financial cushion. A co-signer or larger down payment could mitigate this concern.

**Collateral**

The vehicle to be purchased is valued at $32,000.00 with a requested loan of $28,000.00, resulting in a loan-to-value ratio of 87.5%. While this LTV is within standard auto lending parameters, the relatively high financing percentage means the loan will be underwater early in its term due to vehicle depreciation. GAP insurance should be recommended. The vehicle is a new, standard model with predictable resale values, which provides some comfort regarding long-term collateral adequacy.

**Conditions**

Current auto lending conditions are moderately favorable. Stabilizing interest rates and improving dealer inventory create a reasonable purchasing environment. Dealer incentive programs may offer additional savings for the borrower. The auto loan market remains competitive, providing options for borrowers in this credit tier. However, the borrower should be counseled on the long-term total cost of financing and the importance of building credit through consistent payments on this obligation.""",
    ),
    # ── Profile 8: Seasoned investor - investment property ──────────
    SampleProfile(
        id="sample-008",
        description="Seasoned real estate investor - rental property loan",
        borrower=BorrowerProfile(
            name="Patricia Williams",
            annual_income=175000.00,
            total_debt=320000.00,
            credit_score=760,
            employment_years=20.0,
            collateral_type="Real Estate",
            collateral_value=850000.00,
            loan_amount_requested=400000.00,
            loan_purpose="Investment rental property acquisition",
            market_conditions="Rental market showing strong demand with low vacancy rates. Property values stable with moderate annual appreciation trends.",
        ),
        human_narrative="""**Character**

Patricia Williams demonstrates an excellent credit profile with a 760 credit score, reflecting decades of disciplined financial management. Her 20 years of employment tenure is exceptional and provides the highest level of professional stability assurance. Credit bureau review reveals a long and well-managed credit history with numerous tradelines in good standing. The borrower's extensive experience in real estate investment further reinforces confidence in her financial acumen and management capability.

**Capacity**

Evaluation of repayment capacity must account for the borrower's total leverage position. With annual income of $175,000.00 and total existing debt of $320,000.00, the debt-to-income ratio is approximately 182.9%. While this appears elevated, context is essential: the majority of existing debt is secured by income-producing rental properties whose rental income substantially offsets the debt service burden. Net operating income from her existing portfolio should be factored into capacity analysis. The requested $400,000.00 loan for an additional rental property will carry its own projected rental income stream, further supporting debt coverage.

**Capital**

Ms. Williams maintains a strong capital position rooted in her real estate portfolio. Assets valued at $850,000.00 represent accumulated equity across multiple properties. This substantial asset base far exceeds individual facility risk and provides a robust safety net. Her established portfolio also generates diversified income streams that contribute to financial resilience. The borrower's demonstrated ability to accumulate significant real estate holdings over time confirms capital management competence.

**Collateral**

Real estate collateral valued at $850,000.00 supports the requested $400,000.00 loan, yielding a loan-to-value ratio of approximately 47.1% on the offered collateral. This conservative LTV provides significant equity cushion and well exceeds standard collateral coverage requirements. The property is located in an area with strong rental demand and stable valuations. Professional property management and the borrower's investment track record add qualitative support to the collateral assessment.

**Conditions**

Current rental market conditions are highly favorable for this lending request. Strong rental demand, low vacancy rates, and moderate property value appreciation create an attractive investment environment. The borrower's acquisition strategy is well-aligned with market dynamics that support both rental income generation and long-term capital appreciation. While interest rates are not at historical lows, the projected rental yield on the target property exceeds the cost of financing, ensuring positive leverage on the investment.""",
    ),
    # ── Profile 9: Small business startup ───────────────────────────
    SampleProfile(
        id="sample-009",
        description="Startup entrepreneur - business launch loan",
        borrower=BorrowerProfile(
            name="Marcus Johnson",
            annual_income=45000.00,
            total_debt=15000.00,
            credit_score=700,
            employment_years=2.0,
            collateral_type="Business Assets",
            collateral_value=50000.00,
            loan_amount_requested=80000.00,
            loan_purpose="Technology startup launch",
            market_conditions="Tech startup funding environment tightening. Venture capital more selective, making traditional lending an important alternative for early-stage ventures.",
        ),
        human_narrative="""**Character**

Marcus Johnson presents a good credit profile with a 700 credit score, indicating responsible personal financial management. His 2 years in his current role provide moderate employment stability, though the transition to entrepreneurship introduces career uncertainty. The borrower's personal credit history is clean with no adverse marks. However, as a startup venture, there is no business credit history to evaluate. Character assessment is positive for personal financial behavior but carries inherent startup risk.

**Capacity**

Repayment capacity analysis presents the primary challenge for this request. Current annual income of $45,000.00 with existing debt of $15,000.00 yields a personal debt-to-income ratio of approximately 33.3%, which is manageable. However, the transition to a startup venture means current income may not continue at this level. The $80,000.00 loan would be serviced by projected business revenue, which is inherently uncertain for a pre-revenue company. A detailed business plan with realistic financial projections, including cash flow forecasts and break-even analysis, would be essential for evaluating true repayment capacity.

**Capital**

Mr. Johnson's capital position is limited. Business assets valued at $50,000.00 represent initial investment in equipment and intellectual property. Personal savings committed to the venture demonstrate conviction but also reduce the personal financial safety net. The absence of established business equity or revenue reserves is typical for a startup but increases risk. The borrower's willingness to invest personal capital is a positive signal of commitment.

**Collateral**

Business assets valued at $50,000.00 are offered against an $80,000.00 loan request, producing a loan-to-value ratio of 160%. This represents a materially under-collateralized position. Business assets in a startup context can be difficult to liquidate and may have limited secondary market value, particularly intellectual property and specialized equipment. Additional personal guarantees or SBA guarantee participation would significantly improve the collateral position and reduce institutional risk exposure.

**Conditions**

The technology startup funding environment presents both opportunity and challenge. Tightening venture capital availability means qualified startups are turning to traditional lending, potentially increasing the borrower pool quality. However, the same conditions that constrain VC funding reflect broader caution about startup valuations and business viability. The borrower's specific technology niche, competitive positioning, and go-to-market strategy would need thorough evaluation. SBA lending programs designed for startup ventures may provide appropriate risk-sharing mechanisms for this type of request.""",
    ),
    # ── Profile 10: Medical professional - practice expansion ───────
    SampleProfile(
        id="sample-010",
        description="Medical professional - dental practice expansion",
        borrower=BorrowerProfile(
            name="Dr. Jennifer Liu",
            annual_income=195000.00,
            total_debt=180000.00,
            credit_score=750,
            employment_years=10.0,
            collateral_type="Real Estate",
            collateral_value=650000.00,
            loan_amount_requested=350000.00,
            loan_purpose="Dental practice expansion and equipment",
            market_conditions="Healthcare sector stable with growing demand for dental services. Practice valuations trending upward with favorable reimbursement environment.",
        ),
        human_narrative="""**Character**

Dr. Jennifer Liu presents a strong credit profile with a 750 credit score, reflecting disciplined financial management throughout her professional career. Her 10-year employment history in dentistry demonstrates deep commitment to her profession and established expertise. Credit review reveals a well-managed profile with consistent payment history across both personal and practice-related obligations. The borrower's educational background and professional licensing provide additional confidence in long-term earning potential and career stability.

**Capacity**

The borrower demonstrates good repayment capacity commensurate with her profession. With annual income of $195,000.00 and total debt of $180,000.00 (likely including student loans and existing practice debt), the debt-to-income ratio of approximately 92.3% appears elevated. However, context is important: medical and dental professionals commonly carry higher debt loads from educational investments, and practice-related debt is partially serviced by business cash flows. The expansion loan of $350,000.00 is expected to generate incremental revenue through additional treatment capacity and updated equipment. Pro forma financial projections for the expanded practice should demonstrate adequate debt service coverage.

**Capital**

Dr. Liu's capital position is solid. Real estate holdings valued at $650,000.00, which likely include the practice location and possibly personal residence, provide a meaningful asset base. The equity in these properties significantly exceeds current unsecured obligations. As an established dental practitioner, the practice itself carries goodwill and going-concern value that enhances the overall capital assessment beyond tangible assets alone.

**Collateral**

Real estate valued at $650,000.00 secures the requested $350,000.00 expansion loan, producing a loan-to-value ratio of approximately 53.8%. This provides comfortable collateral coverage well within standard lending parameters. The property likely includes the practice location, which benefits from tenant improvements and specialized build-out that support its valuation. Real estate in established commercial/medical corridors tends to maintain stable values. Equipment purchased with loan proceeds would provide additional collateral value as it is acquired.

**Conditions**

Healthcare sector conditions strongly support this lending request. Growing demand for dental services, favorable insurance reimbursement trends, and increasing patient volumes create a positive operating environment. Practice expansion in this context appears well-timed and strategically sound. The dental profession has historically demonstrated recession-resistant demand characteristics, providing additional comfort regarding long-term repayment reliability. The loan purpose of practice expansion and equipment modernization directly supports revenue growth and operational efficiency.""",
    ),
    # ── Profile 11: Retiree - reverse mortgage scenario ─────────────
    SampleProfile(
        id="sample-011",
        description="Retiree - home equity line for retirement supplement",
        borrower=BorrowerProfile(
            name="George Martinez",
            annual_income=42000.00,
            total_debt=8000.00,
            credit_score=740,
            employment_years=0.0,
            collateral_type="Residential Property",
            collateral_value=380000.00,
            loan_amount_requested=100000.00,
            loan_purpose="Home equity line for retirement income supplement",
            market_conditions="Stable housing market with low turnover. Interest rates favorable for home equity products. Senior lending programs expanding.",
        ),
        human_narrative="""**Character**

George Martinez presents a solid credit profile with a 740 credit score, reflecting a long history of responsible credit management. While the borrower is retired with 0 years of current employment, his credit file demonstrates decades of consistent financial behavior. The absence of any derogatory marks or collection accounts across a lengthy credit history speaks to deeply ingrained fiscal discipline. Character assessment is strong based on historical performance.

**Capacity**

Repayment capacity must be evaluated through the lens of retirement income. With fixed annual income of $42,000.00 (likely from Social Security, pension, and/or retirement account distributions) and minimal existing debt of $8,000.00, the current debt-to-income ratio is approximately 19%, which is excellent. However, the fixed nature of retirement income limits future growth potential. The $100,000.00 home equity line is structured as a draw facility rather than a term loan, providing flexibility in usage and repayment. Monthly draw amounts and repayment structure should be designed to ensure sustainability within the borrower's fixed income constraints.

**Capital**

Mr. Martinez's capital position is anchored by his residential property valued at $380,000.00 with minimal existing encumbrances. This represents significant accumulated wealth, likely the result of decades of homeownership and mortgage amortization. The low existing debt relative to asset value indicates a conservative financial posture. Retirement account balances and other investment holdings, if present, would further support the capital assessment. The property equity represents the borrower's primary financial reserve.

**Collateral**

The residential property valued at $380,000.00 provides strong collateral coverage for the requested $100,000.00 facility, with a loan-to-value ratio of approximately 26.3%. This conservative LTV provides substantial equity protection and is well within guidelines for home equity products. The property appears to be a long-held primary residence in stable condition. Local housing market stability supports the ongoing adequacy of collateral coverage throughout the facility term.

**Conditions**

Current conditions are favorable for home equity lending to qualified retirees. Stable housing values protect collateral positions, and competitive interest rates on home equity products reduce the cost of borrowing. The expanding landscape of senior lending programs provides flexible structuring options. The borrower's purpose of supplementing retirement income is a common and well-understood use case. The primary risk consideration is the long-term sustainability of draws against the line relative to the borrower's fixed income and life expectancy planning.""",
    ),
    # ── Profile 12: Agricultural borrower ───────────────────────────
    SampleProfile(
        id="sample-012",
        description="Agricultural borrower - farm expansion loan",
        borrower=BorrowerProfile(
            name="Linda Olson",
            annual_income=88000.00,
            total_debt=110000.00,
            credit_score=690,
            employment_years=12.0,
            collateral_type="Agricultural Land",
            collateral_value=520000.00,
            loan_amount_requested=200000.00,
            loan_purpose="Farm expansion and equipment upgrade",
            market_conditions="Agricultural commodity prices stabilizing after volatility. Strong demand for locally sourced produce. Government agricultural subsidies and programs available.",
        ),
        human_narrative="""**Character**

Linda Olson demonstrates a fair-to-good credit profile with a 690 credit score. Her 12 years operating her agricultural enterprise reflects deep commitment to the farming profession and demonstrates operational longevity that many agricultural ventures do not achieve. Credit history shows generally consistent management with minor seasonal variations that are common in agriculture-dependent income streams. The borrower's long tenure in farming and community ties support a positive character assessment.

**Capacity**

Repayment capacity requires agricultural-specific analysis. Annual income of $88,000.00 against total debt of $110,000.00 produces a debt-to-income ratio of approximately 125%, which is elevated. However, agricultural operations commonly carry higher debt ratios due to the capital-intensive nature of farming, and income can vary significantly year-to-year based on crop yields, commodity prices, and weather conditions. The requested $200,000.00 expansion loan should be evaluated against projected revenue improvements from expanded acreage and upgraded equipment. Historical crop revenue trends, forward contracts, and government program participation would provide essential context for true capacity assessment.

**Capital**

Ms. Olson's capital position benefits from her agricultural land holdings valued at $520,000.00. Farmland has historically been a stable and appreciating asset class, and the borrower's equity in the land provides meaningful protection. However, the gap between land value and total obligations (existing plus requested) narrows the net equity position. Working capital reserves and crop insurance coverage should be evaluated to determine the borrower's ability to manage cash flow volatility inherent in agricultural operations.

**Collateral**

Agricultural land valued at $520,000.00 provides collateral for the $200,000.00 loan request, yielding a loan-to-value ratio of approximately 38.5%. This conservative LTV is well within agricultural lending standards and provides strong collateral coverage. Farmland is a durable asset class with long-term appreciation trends, though local market conditions can affect valuations. The productive capacity of the land enhances its value beyond pure real estate considerations. Equipment purchased with loan proceeds would provide additional collateral support.

**Conditions**

Agricultural market conditions present a mixed but cautiously optimistic environment. Commodity price stabilization after recent volatility provides more predictable revenue planning. Growing consumer demand for locally sourced produce supports the borrower's market positioning. Government agricultural subsidies and Farm Service Agency programs provide important safety nets and may offer advantageous lending terms. Weather risk and climate variability remain inherent considerations for any agricultural lending decision. Crop insurance and diversification strategies should be evaluated as part of the overall risk assessment.""",
    ),
    # ══════════════════════════════════════════════════════════════════
    # LAY-PERSON / NON-NATIVE ENGLISH PROFILES (Phase 3)
    # Human narratives written by non-experts: typos, informal language,
    # imperfect financial reasoning, and sometimes missing sections.
    # ══════════════════════════════════════════════════════════════════
    # ── Profile 13: ESL small-business owner ─────────────────────────
    SampleProfile(
        id="sample-013",
        description="ESL small-business owner - restaurant expansion (lay-person narrative)",
        profile_type="lay_person",
        borrower=BorrowerProfile(
            name="Carlos Mendez",
            annual_income=78000.00,
            total_debt=45000.00,
            credit_score=695,
            employment_years=7.0,
            collateral_type="Commercial Property",
            collateral_value=310000.00,
            loan_amount_requested=150000.00,
            loan_purpose="Restaurant expansion and second location",
            market_conditions="Food service industry recovering post-pandemic with strong consumer spending on dining. Rising food costs partially offset by increased foot traffic.",
        ),
        human_narrative="""**Character**

Carlos Mendez he has been running his restaurant for 7 year now and the bussiness is doing good. His credit score is 695 wich is not the best but is ok I think. He always pay his bills on time mostly and the customers they love his food. He is very hard worker and dedicate to his bussiness.

**Capacity**

He make $78,000 per year and he owe about $45,000 in debts. I dont know the exact ratio but it seem like he can handle more debt because the restaurant make good money. He want $150,000 for open a second location wich is alot of money but the first restaurant is profitable so maybe the second one will be to. The monthly payment should be managable.

**Capital**

Carlos have a commercial property worth $310,000 that is his restaurant building. He dont have much savings outside of this but the property is worth alot. I think he put most of his money back into the bussiness wich is normal for restaurant owners.

**Collateral**

The restaurant property is worth $310,000 and he want to borrow $150,000 so that seem like good coverage. The building is in a good location with lots of foot trafic. If something goes wrong the bank can sell the property easy I think.

**Conditions**

The restaurant industry is doing better now after covid. People are eating out more and his area have lots of new apartments being built wich means more customers. Food costs are going up but he has been able to raise his prices a little. I think its a good time to expand.""",
    ),
    # ── Profile 14: Young borrower with informal language ────────────
    SampleProfile(
        id="sample-014",
        description="Young gig-worker - personal loan (informal lay-person narrative)",
        profile_type="lay_person",
        borrower=BorrowerProfile(
            name="Jayden Brooks",
            annual_income=38000.00,
            total_debt=12000.00,
            credit_score=640,
            employment_years=1.5,
            collateral_type="Vehicle",
            collateral_value=18000.00,
            loan_amount_requested=15000.00,
            loan_purpose="Debt consolidation and vehicle repair",
            market_conditions="Gig economy expanding rapidly but with increasing regulatory uncertainty. Consumer lending rates elevated for sub-prime borrowers.",
        ),
        human_narrative="""**Character**

Ok so Jayden is pretty young hes only been working for like a year and a half doing gig work like doordash and stuff. His credit score is 640 which honestly isnt great but hes still building his credit. He hasnt missed any payments or anything bad like that so thats good. Seems like a responsible kid just starting out.

**Capacity**

He makes about 38k a year which isnt alot but he only owes 12 grand right now. The loan hes asking for is $15,000 to pay off some credit cards and fix his car. If he consolidates his debts his monthly payments would probly go down which would help. But gig work income can be inconsistant so thats kinda risky.

**Capital**

Jayden doesnt really have much in terms of assets. He has a car worth about $18,000 and thats pretty much it. No savings account to speak of and no property or investments. Hes young tho so thats kinda expected. Not ideal for a loan but its what it is.

**Collateral**

His car is worth $18,000 and he wants to borrow $15,000 so at least the car covers the loan amount basicly. Cars lose value fast tho so in a couple years it might not be worth as much. Its a decent car from what I can tell so it should hold some value.

**Conditions**

The gig economy is growing but its not the most stable job. The government keeps talking about new rules for gig workers that could change things. Interest rates are kinda high right now especially for someone with his credit score. I think the loan makes sense for consolidating his debt tho because hed save on interest overall.""",
    ),
    # ── Profile 15: Non-native English speaker home loan ─────────────
    SampleProfile(
        id="sample-015",
        description="Non-native English speaker - home purchase (ESL narrative with gaps)",
        profile_type="lay_person",
        borrower=BorrowerProfile(
            name="Anh Tran",
            annual_income=92000.00,
            total_debt=30000.00,
            credit_score=730,
            employment_years=5.0,
            collateral_type="Residential Property",
            collateral_value=400000.00,
            loan_amount_requested=320000.00,
            loan_purpose="Primary residence purchase",
            market_conditions="Housing market showing moderate appreciation with balanced inventory levels. Mortgage rates declining from recent peaks, improving buyer affordability.",
        ),
        human_narrative="""**Character**

Anh Tran have credit score 730, this is good score I think. She work at same company for 5 years now as software engineer so she have stable job. She pay all her bill on time and never have problem with credit card or loan before. She is responsable person with money.

**Capacity**

She earn $92,000 every year and owe only $30,000 right now. She want buy house for $400,000 and need loan $320,000. Her income is good for this kind of loan I believe. The monthly mortgage payment will be maybe $2,000 or $2,500 which she can afford with her salary. She also get bonus at work sometime.

**Capital**

Anh have save money for downpayment, she put down $80,000 which is 20% of house price. This show she is good at saving money. She also have some money in retirement account from her job. I think her financial situation is quite good for buying first home.

**Conditions**

Housing market is ok right now. Interest rate for mortgage coming down a little bit which is good for buyer. The area where she want to buy have good school and growing neighborhood. Property value in this area have been going up steady. I think it is good time for her to buy house.""",
    ),
]
