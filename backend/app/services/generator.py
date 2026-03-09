"""
AI narrative generation service.
Uses OpenAI GPT via LangChain when API key is available,
otherwise uses mock generation.
"""

import os

from app.models.schemas import BorrowerProfile

MOCK_MODE = not os.getenv("OPENAI_API_KEY")


CREDIT_NARRATIVE_PROMPT = """\
You are an experienced credit analyst at a financial institution.
Based on the following borrower profile, write a detailed credit
narrative assessment structured around the 5 Cs of Credit framework.

Borrower Profile:
- Name: {name}
- Annual Income: ${annual_income:,.2f}
- Total Debt: ${total_debt:,.2f}
- Credit Score: {credit_score}
- Employment: {employment_years} years at current employer
- Collateral Type: {collateral_type}
- Collateral Value: ${collateral_value:,.2f}
- Loan Amount Requested: ${loan_amount_requested:,.2f}
- Loan Purpose: {loan_purpose}
- Market Conditions: {market_conditions}

Please structure your narrative with the following sections:
1. Character - Assess the borrower's credit history and track record
2. Capacity - Evaluate the borrower's ability to repay
3. Capital - Analyze the borrower's net worth and reserves
4. Collateral - Assess the assets pledged to secure the loan
5. Conditions - Consider the economic environment and loan terms

Write in a professional, analytical tone typical of credit analysts."""


async def generate_narrative(borrower: BorrowerProfile) -> str:
    """Generate a credit narrative for the given borrower profile."""
    if MOCK_MODE:
        return _generate_mock_narrative(borrower)
    return await _generate_ai_narrative(borrower)


async def _generate_ai_narrative(borrower: BorrowerProfile) -> str:
    """Generate narrative using OpenAI GPT via LangChain."""
    from langchain_core.messages import HumanMessage, SystemMessage
    from langchain_openai import ChatOpenAI

    llm = ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0.3,
        api_key=os.getenv("OPENAI_API_KEY"),
    )

    prompt = CREDIT_NARRATIVE_PROMPT.format(
        name=borrower.name,
        annual_income=borrower.annual_income,
        total_debt=borrower.total_debt,
        credit_score=borrower.credit_score,
        employment_years=borrower.employment_years,
        collateral_type=borrower.collateral_type,
        collateral_value=borrower.collateral_value,
        loan_amount_requested=borrower.loan_amount_requested,
        loan_purpose=borrower.loan_purpose,
        market_conditions=borrower.market_conditions,
    )

    messages = [
        SystemMessage(
            content="You are a professional credit analyst.",
        ),
        HumanMessage(content=prompt),
    ]

    response = await llm.ainvoke(messages)
    return response.content


def _generate_mock_narrative(borrower: BorrowerProfile) -> str:
    """Generate a mock narrative for demo/testing without API key."""
    dti = (
        borrower.total_debt / borrower.annual_income
        if borrower.annual_income > 0 else 999
    )
    ltv = (
        borrower.loan_amount_requested / borrower.collateral_value
        if borrower.collateral_value > 0 else 999
    )

    if borrower.credit_score >= 750:
        credit_assess = (
            "excellent credit history with a strong"
            " track record of timely payments"
        )
    elif borrower.credit_score >= 700:
        credit_assess = (
            "good credit history with generally"
            " consistent payment behavior"
        )
    elif borrower.credit_score >= 650:
        credit_assess = (
            "fair credit history with some minor"
            " delinquencies noted"
        )
    else:
        credit_assess = (
            "below-average credit history that"
            " warrants additional scrutiny"
        )

    if dti < 0.3:
        cap_assess = (
            "strong repayment capacity with a"
            " healthy debt-to-income ratio"
        )
    elif dti < 0.5:
        cap_assess = (
            "adequate repayment capacity, though"
            " the debt-to-income ratio should be monitored"
        )
    else:
        cap_assess = (
            "constrained repayment capacity due"
            " to elevated debt-to-income ratio"
        )

    manageable = "manageable" if dti < 0.5 else "challenging"
    cushion = (
        "adequate"
        if borrower.collateral_value > borrower.loan_amount_requested
        else "limited"
    )
    capital_base = (
        "a reasonable"
        if borrower.collateral_value > borrower.total_debt
        else "a limited"
    )
    ltv_assess = (
        "within acceptable parameters"
        if ltv < 0.8
        else "elevated and may require additional consideration"
    )
    is_standard = borrower.collateral_type.lower() in [
        "real estate", "property", "residential property",
    ]
    collateral_note = (
        "a standard and marketable asset"
        if is_standard
        else "noted and should be assessed for liquidity"
    )
    aligns = (
        "aligns well"
        if borrower.credit_score >= 700
        else "should be carefully evaluated"
    )
    env_assess = (
        "supports"
        if borrower.credit_score >= 700 and dti < 0.5
        else "warrants careful consideration for"
    )

    return (
        f"**Character**\n\n"
        f"The borrower, {borrower.name}, demonstrates"
        f" {credit_assess}. With a credit score of"
        f" {borrower.credit_score}, the borrower has shown a"
        f" pattern of financial responsibility. The borrower"
        f" has maintained stable employment for"
        f" {borrower.employment_years} years, indicating"
        f" reliability and consistency.\n\n"
        f"**Capacity**\n\n"
        f"Analysis of the borrower's financial position"
        f" reveals {cap_assess}. With an annual income of"
        f" ${borrower.annual_income:,.2f} against total"
        f" outstanding debt of ${borrower.total_debt:,.2f},"
        f" the debt-to-income ratio stands at {dti:.1%}."
        f" The requested loan amount of"
        f" ${borrower.loan_amount_requested:,.2f} for"
        f" {borrower.loan_purpose} appears {manageable}"
        f" given the current financial obligations.\n\n"
        f"**Capital**\n\n"
        f"The borrower's financial reserves and net worth"
        f" position provide {cushion} cushion. The difference"
        f" between the collateral value and existing"
        f" obligations suggests {capital_base} capital base"
        f" to support the requested financing.\n\n"
        f"**Collateral**\n\n"
        f"The borrower offers {borrower.collateral_type}"
        f" valued at ${borrower.collateral_value:,.2f} as"
        f" collateral for the requested loan of"
        f" ${borrower.loan_amount_requested:,.2f}. This"
        f" results in a loan-to-value ratio of {ltv:.1%},"
        f" which is {ltv_assess}. The collateral type is"
        f" {collateral_note}.\n\n"
        f"**Conditions**\n\n"
        f"Current market conditions are characterized as:"
        f" {borrower.market_conditions}. The loan purpose"
        f" of {borrower.loan_purpose} {aligns} with current"
        f" economic conditions. Overall, the lending"
        f" environment {env_assess} this type of credit"
        f" facility."
    )
