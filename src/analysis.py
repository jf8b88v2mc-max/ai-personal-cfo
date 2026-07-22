import pandas as pd


def calculate_summary(dataframe: pd.DataFrame) -> dict:
    """Calculate headline financial measures."""

    total_income = dataframe["Income"].sum()
    total_expenses = dataframe["Expense"].sum()
    net_cash_flow = total_income - total_expenses

    savings_rate = (
        net_cash_flow / total_income
        if total_income > 0
        else 0
    )

    return {
    "total_income": float(total_income),
    "total_expenses": float(total_expenses),
    "net_cash_flow": float(net_cash_flow),
    "savings_rate": float(savings_rate),
}


def category_summary(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Summarise expenses by category."""

    expenses = dataframe[dataframe["Expense"] > 0]

    summary = (
        expenses.groupby("Category", as_index=False)
        .agg(
            Expenses=("Expense", "sum"),
            Transactions=("Expense", "size"),
        )
        .sort_values("Expenses", ascending=False)
    )

    return summary