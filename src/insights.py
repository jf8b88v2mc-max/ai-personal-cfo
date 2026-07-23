import pandas as pd


def generate_insights(
    summary: dict,
    budget_comparison: pd.DataFrame,
    largest_expenses: pd.DataFrame,
):
    """Generate rule-based financial insights."""

    insights = []

    # Cash flow
    if summary["net_cash_flow"] > 0:
        insights.append(
            f"You had a positive cash flow of "
            f"${summary['net_cash_flow']:,.0f}."
        )
    else:
        insights.append(
            f"You had a negative cash flow of "
            f"${abs(summary['net_cash_flow']):,.0f}."
        )

    # Savings rate
    insights.append(
        f"Your savings rate was "
        f"{summary['savings_rate']:.1%}."
    )

    # Largest expense category
    if not budget_comparison.empty:
        largest_category = budget_comparison.sort_values(
            "Actual",
            ascending=False,
        ).iloc[0]

        total_expenses = summary["total_expenses"]

        if total_expenses > 0:
            spending_share = (
                largest_category["Actual"] / total_expenses
            )

            insights.append(
                f"{largest_category['Category']} was your largest "
                f"expense category at "
                f"${largest_category['Actual']:,.0f}, "
                f"representing {spending_share:.1%} "
                f"of total spending."
            )

    # Categories over budget
    overspent = budget_comparison[
        budget_comparison["Variance"] > 0
    ].copy()

    if overspent.empty:
        insights.append(
            "You stayed within budget across all categories."
        )
    else:
        worst_amount = overspent.sort_values(
            "Variance",
            ascending=False,
        ).iloc[0]

        insights.append(
            f"You exceeded your budget most in "
            f"{worst_amount['Category']} by "
            f"${worst_amount['Variance']:,.0f}."
        )

        valid_percentages = overspent[
            overspent["Budget"] > 0
        ]

        if not valid_percentages.empty:
            worst_percentage = valid_percentages.sort_values(
                "Variance %",
                ascending=False,
            ).iloc[0]

            insights.append(
                f"{worst_percentage['Category']} was "
                f"{worst_percentage['Variance %']:.1%} "
                f"over budget."
            )

    # Largest transaction
    if not largest_expenses.empty:
        largest_transaction = largest_expenses.iloc[0]

        insights.append(
            f"Your largest transaction was "
            f"${largest_transaction['Expense']:,.0f} at "
            f"'{largest_transaction['Description']}' "
            f"({largest_transaction['Category']})."
        )

    return insights