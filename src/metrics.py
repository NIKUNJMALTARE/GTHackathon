from typing import Dict, Any

import pandas as pd


def compute_global_kpis(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Compute global KPIs across all campaigns.
    """
    total_impressions = df["Impressions"].sum()
    total_clicks = df["Clicks"].sum()
    total_engagement = df["Engagement_Score"].sum()

    ctr = (total_clicks / total_impressions) if total_impressions else 0.0
    avg_conversion_rate = df["Conversion_Rate"].mean()
    avg_roi = df["ROI"].mean()
    avg_acquisition_cost = df["Acquisition_Cost"].mean()

    return {
        "total_impressions": int(total_impressions),
        "total_clicks": int(total_clicks),
        "total_engagement_score": float(total_engagement),
        "ctr": float(ctr),
        "avg_conversion_rate": float(avg_conversion_rate),
        "avg_roi": float(avg_roi),
        "avg_acquisition_cost": float(avg_acquisition_cost),
    }


def compute_grouped_metrics(df: pd.DataFrame) -> Dict[str, pd.DataFrame]:
    """
    Compute grouped metrics for campaigns, channels, and locations.
    """
    by_campaign = (
        df.groupby("Campaign_ID")
        .agg(
            Company=("Company", "first"),
            Campaign_Type=("Campaign_Type", "first"),
            Channel_Used=("Channel_Used", "first"),
            Location=("Location", "first"),
            Customer_Segment=("Customer_Segment", "first"),
            Clicks=("Clicks", "sum"),
            Impressions=("Impressions", "sum"),
            Conversion_Rate=("Conversion_Rate", "mean"),
            Acquisition_Cost=("Acquisition_Cost", "mean"),
            ROI=("ROI", "mean"),
            Engagement_Score=("Engagement_Score", "mean"),
        )
        .reset_index()
    )
    by_campaign["CTR"] = (
        by_campaign["Clicks"] / by_campaign["Impressions"]
    ).fillna(0.0)

    by_channel = (
        df.groupby("Channel_Used")
        .agg(
            Clicks=("Clicks", "sum"),
            Impressions=("Impressions", "sum"),
            ROI=("ROI", "mean"),
            Conversion_Rate=("Conversion_Rate", "mean"),
            Acquisition_Cost=("Acquisition_Cost", "mean"),
        )
        .reset_index()
    )
    by_channel["CTR"] = (by_channel["Clicks"] / by_channel["Impressions"]).fillna(
        0.0
    )

    by_location = (
        df.groupby("Location")
        .agg(
            Clicks=("Clicks", "sum"),
            Impressions=("Impressions", "sum"),
            ROI=("ROI", "mean"),
            Conversion_Rate=("Conversion_Rate", "mean"),
        )
        .reset_index()
    )
    by_location["CTR"] = (
        by_location["Clicks"] / by_location["Impressions"]
    ).fillna(0.0)

    return {
        "by_campaign": by_campaign,
        "by_channel": by_channel,
        "by_location": by_location,
    }
