import pandas as pd


def answer_financial_question(
    question: str,
    summary: dict,
    budget_comparison: pd.DataFrame,
    largest_expenses: pd.DataFrame,
) -> str:
    """Answer common finance questions using deterministic rules."""

    question = question.lower().strip()

    if not question:
        return "Enter a question about your finances."

    if "cash flow" in question:
        net_cash_flow = summary["net_cash_flow"]

        if net_cash_flow >= 0:
            return (
                f"Your net cash flow was positive at "
                f"${net_cash_flow:,.0f}."
            )

        return (
            f"Your net cash flow was negative at "
            f"${abs(net_cash_flow):,.0f}."
        )

    if "savings rate" in question:
        return (
            f"Your savings rate was "
            f"{summary['savings_rate']:.1%}."
        )

    if (
        "largest expense" in question
        or "biggest expense" in question
        or "spent the most" in question
    ):
        if largest_expenses.empty:
            return "No expense transactions were found."

        largest = largest_expenses.iloc[0]

        return (
            f"Your largest transaction was "
            f"${largest['Expense']:,.0f} at "
            f"{largest['Description']} "
            f"({largest['Category']})."
        )

    if "over budget" in question:
        overspent = budget_comparison[
            budget_comparison["Variance"] > 0
        ]

        if overspent.empty:
            return "You stayed within budget across all categories."

        worst = overspent.sort_values(
            "Variance",
            ascending=False,
        ).iloc[0]

        return (
            f"You exceeded your budget most in "
            f"{worst['Category']} by "
            f"${worst['Variance']:,.0f}."
        )

    return (
        "I can currently answer questions about cash flow, "
        "savings rate, largest expenses, and budget overspending."
    )