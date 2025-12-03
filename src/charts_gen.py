from pathlib import Path
from typing import Dict

import matplotlib.pyplot as plt
import pandas as pd

from src.config import CHARTS_DIR


def generate_charts(
    df: pd.DataFrame, grouped_metrics: Dict[str, pd.DataFrame]
) -> Dict[str, Path]:
    """
    Generate key charts and save them to the charts directory.
    Returns a dict mapping chart name to file path.
    """
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    paths: Dict[str, Path] = {}

    # 1) Clicks over time (total)
    by_date = df.groupby("Date")["Clicks"].sum().reset_index()
    if not by_date.empty:
        plt.figure()
        plt.plot(by_date["Date"], by_date["Clicks"])
        plt.title("Total Clicks Over Time")
        plt.xlabel("Date")
        plt.ylabel("Clicks")
        plt.tight_layout()
        path = CHARTS_DIR / "clicks_over_time.png"
        plt.savefig(path)
        plt.close()
        paths["clicks_over_time"] = path

    # 2) ROI by Channel
    by_channel = grouped_metrics["by_channel"]
    if not by_channel.empty:
        plt.figure()
        plt.bar(by_channel["Channel_Used"], by_channel["ROI"])
        plt.title("Average ROI by Channel")
        plt.xlabel("Channel")
        plt.ylabel("ROI")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        path = CHARTS_DIR / "roi_by_channel.png"
        plt.savefig(path)
        plt.close()
        paths["roi_by_channel"] = path

    # 3) Top 10 campaigns by CTR
    by_campaign = grouped_metrics["by_campaign"]
    if not by_campaign.empty:
        top_n = by_campaign.sort_values("CTR", ascending=False).head(10)
        plt.figure()
        plt.bar(top_n["Campaign_ID"].astype(str), top_n["CTR"] * 100.0)
        plt.title("Top 10 Campaigns by CTR")
        plt.xlabel("Campaign ID")
        plt.ylabel("CTR (%)")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        path = CHARTS_DIR / "ctr_by_campaign.png"
        plt.savefig(path)
        plt.close()
        paths["ctr_by_campaign"] = path

    return paths
