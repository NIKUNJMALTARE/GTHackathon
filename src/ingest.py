from pathlib import Path
from typing import Union

import pandas as pd

from src.config import REQUIRED_COLUMNS


def load_data(csv_path: Union[str, Path]) -> pd.DataFrame:
    """
    Load and validate the marketing campaign CSV.
    Ensures required columns exist and parses Date column.
    """
    csv_path = Path(csv_path)
    if not csv_path.exists():
        raise FileNotFoundError(f"Input CSV not found: {csv_path}")

    df = pd.read_csv(csv_path)

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns in CSV: {missing}")

    # Parse date
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"])

    # Basic type casting for numeric fields
    numeric_cols = [
        "Conversion_Rate",
        "Acquisition_Cost",
        "ROI",
        "Clicks",
        "Impressions",
        "Engagement_Score",
    ]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["Clicks", "Impressions"])

    # Sort by date for time-based analyses
    df = df.sort_values("Date").reset_index(drop=True)
    return df
