"""Our approved information. "Maple Home Loans" and every figure here are made up.

Whatever is written here is exactly what the customer reads.
"""

RATES = {15: 5.75, 30: 6.50}  # years: yearly interest rate in percent

# id: (search keywords, approved answer text)
ENTRIES = {
    "loan-types": (
        "kinds options products fixed adjustable fha va offer",
        "We offer 15-year and 30-year fixed-rate loans, FHA loans and VA loans. "
        "We do not offer adjustable-rate loans.",
    ),
    "rates": (
        "interest rate today current apr percent",
        f"Our current fixed rates are {RATES[30]:.2f}% for 30 years and {RATES[15]:.2f}% for 15 years.",
    ),
    "down-payment": (
        "down payment minimum deposit put upfront",
        "The minimum down payment is 5% on a fixed-rate loan, 3.5% on an FHA loan and 0% on a VA loan.",
    ),
    "credit-score": (
        "credit score minimum fico bad poor history qualify",
        "The minimum credit score is 620 for a fixed-rate or VA loan and 580 for an FHA loan.",
    ),
    "debt-to-income": (
        "debt income ratio dti afford salary qualify",
        "Your total monthly debts, including the new mortgage payment, can be at most 43% "
        "of your monthly income before tax.",
    ),
    "mortgage-insurance": (
        "insurance pmi private remove cancel",
        "With less than 20% down you pay private mortgage insurance (PMI). "
        "You can ask us to remove it once you own 20% of the home.",
    ),
    "closing-costs": (
        "closing costs fees charges",
        "Closing costs are usually 2% to 5% of the loan amount.",
    ),
    "rate-lock": (
        "rate lock hold guarantee days expire",
        "We can lock your rate for 45 days at no charge.",
    ),
    "documents": (
        "documents paperwork need apply application proof",
        "To apply, bring photo ID, two recent pay stubs, two years of tax returns "
        "and two months of bank statements.",
    ),
    "prepayment": (
        "prepayment pay off early extra payments penalty",
        "There is no penalty for paying your loan off early.",
    ),
}
