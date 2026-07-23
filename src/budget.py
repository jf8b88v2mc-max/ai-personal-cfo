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
def budget_vs_actual(budget_df, transactions_df):
    actual = (
        transactions_df.groupby("Category", as_index=False)["Expense"]
        .sum()
        .rename(columns={"Expense": "Actual"})
    )

    comparison = budget_df.merge(
        actual,
        on="Category",
        how="left",
    )

    comparison["Actual"] = comparison["Actual"].fillna(0)

    comparison["Variance"] = (
        comparison["Actual"] - comparison["Budget"]
    )

    comparison["Variance %"] = 0.0

    has_budget = comparison["Budget"] > 0

    comparison.loc[has_budget, "Variance %"] = (
        comparison.loc[has_budget, "Variance"]
        / comparison.loc[has_budget, "Budget"]
    )

    return comparison.sort_values(
        "Variance",
        ascending=False,
    )