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


def monthly_cashflow_summary(
    dataframe: pd.DataFrame,
) -> pd.DataFrame:
    """Summarise income, expenses and net cash flow by month."""

    summary = (
        dataframe.groupby("Month", as_index=False)
        .agg(
            Income=("Income", "sum"),
            Expenses=("Expense", "sum"),
        )
        .sort_values("Month")
    )

    summary["Net Cash Flow"] = (
        summary["Income"] - summary["Expenses"]
    )

    return summary

def filter_by_month(
    dataframe: pd.DataFrame,
    month: str,
) -> pd.DataFrame:
    """Return transactions for the selected month."""

    if month == "All":
        return dataframe

    return dataframe[
        dataframe["Month"] == month
    ]

def top_transactions(
    dataframe: pd.DataFrame,
    limit: int = 10,
) -> pd.DataFrame:
    """Return the largest expense transactions."""

    return (
        dataframe[dataframe["Expense"] > 0]
        .sort_values("Expense", ascending=False)
        .head(limit)
        [
            [
                "Date",
                "Description",
                "Category",
                "Expense",
            ]
        ]
    )

def filter_by_category(
    dataframe: pd.DataFrame,
    category: str,
) -> pd.DataFrame:
    """Return transactions for the selected category."""

    if category == "All":
        return dataframe

    return dataframe[
        dataframe["Category"] == category
    ]

def largest_transactions(df, limit=3):
    """
    Return the largest expense transactions.
    """

    expenses = (
        df[df["Expense"] > 0]
        .sort_values("Expense", ascending=False)
        .head(limit)
    )

    return expenses[
        [
            "Date",
            "Description",
            "Category",
            "Expense",
        ]
    ]