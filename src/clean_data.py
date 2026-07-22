

import pandas as pd


def clean_transactions(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Clean and standardise transaction data."""

    cleaned = dataframe.copy()

    # Convert dates
    cleaned["Date"] = pd.to_datetime(
        cleaned["Date"],
        errors="coerce"
    )

    # Standardise descriptions
    cleaned["Description"] = (
        cleaned["Description"]
        .astype(str)
        .str.strip()
        .str.upper()
    )

    # Convert amounts
    cleaned["Amount"] = pd.to_numeric(
        cleaned["Amount"],
        errors="coerce"
    )

    # Remove bad rows
    cleaned = cleaned.dropna(
        subset=["Date", "Description", "Amount"]
    )

    # Create Income and Expense columns
    cleaned["Income"] = cleaned["Amount"].clip(lower=0)

    cleaned["Expense"] = (
        cleaned["Amount"]
        .clip(upper=0)
        .abs()
    )

    # Create Month column
    cleaned["Month"] = (
        cleaned["Date"]
        .dt.to_period("M")
        .astype(str)
    )

    return cleaned
