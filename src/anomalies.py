from typing import List, Dict, Any

import pandas as pd


def detect_anomalies(df: pd.DataFrame) -> List[Dict[str, Any]]:
    """
    Simple anomaly detection:
    - For each campaign, compute mean and std of daily clicks.
    - Flag days where clicks are > mean + 2*std (spike) or < mean - 2*std (drop).
    Returns a list of anomaly dicts.
    """
    anomalies: List[Dict[str, Any]] = []

    if df.empty:
        return anomalies

    # Aggregate daily clicks per campaign
    grouped = df.groupby(["Campaign_ID", "Date"])["Clicks"].sum().reset_index()

    for campaign_id, sub in grouped.groupby("Campaign_ID"):
        if len(sub) < 3:
            continue  # not enough data points

        clicks = sub["Clicks"]
        mean = clicks.mean()
        std = clicks.std(ddof=0)

        if std == 0:
            continue

        upper = mean + 2 * std
        lower = mean - 2 * std

        for _, row in sub.iterrows():
            value = row["Clicks"]
            if value > upper:
                anomalies.append(
                    {
                        "campaign_id": campaign_id,
                        "date": row["Date"],
                        "metric": "Clicks",
                        "value": float(value),
                        "type": "spike",
                        "mean": float(mean),
                        "std": float(std),
                    }
                )
            elif value < lower:
                anomalies.append(
                    {
                        "campaign_id": campaign_id,
                        "date": row["Date"],
                        "metric": "Clicks",
                        "value": float(value),
                        "type": "drop",
                        "mean": float(mean),
                        "std": float(std),
                    }
                )

    return anomalies
