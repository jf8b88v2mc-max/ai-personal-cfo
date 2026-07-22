from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = {"Date", "Description", "Amount"}


def load_transactions(file_source) -> pd.DataFrame:
    """Load transactions from a CSV path or uploaded file."""

    if isinstance(file_source, (str, Path)):
        path = Path(file_source)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")

    dataframe = pd.read_csv(file_source)

    missing_columns = REQUIRED_COLUMNS - set(dataframe.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

    return dataframe