import pandas as pd


def load_budget(filepath: str) -> pd.DataFrame:
    """Load and validate monthly budget data."""

    budget = pd.read_csv(filepath)

    budget["Category"] = (
        budget["Category"]
        .astype(str)
        .str.strip()
    )

    budget["Budget"] = pd.to_numeric(
        budget["Budget"],
        errors="coerce",
    )

    budget = budget.dropna(
        subset=["Category", "Budget"],
    )

    return budget

def budget_vs_actual(
    budget: pd.DataFrame,
    transactions: pd.DataFrame,
) -> pd.DataFrame:
    """Compare budget with actual expenses by category."""

    actual = (
        transactions.groupby("Category", as_index=False)
        .agg(
            Actual=("Expense", "sum"),
        )
    )

    comparison = budget.merge(
        actual,
        on="Category",
        how="left",
    )

    comparison["Actual"] = (
        comparison["Actual"]
        .fillna(0)
    )

    comparison["Variance"] = (
        comparison["Budget"] - comparison["Actual"]
    )

    comparison["Variance %"] = (
        comparison["Variance"] / comparison["Budget"]
    )

    return comparison.sort_values(
        "Variance"
    )