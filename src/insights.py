from typing import List, Dict, Any

import pandas as pd


def build_insight_cards(
    global_kpis: Dict[str, Any],
    grouped_metrics: Dict[str, pd.DataFrame],
    anomalies: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    """
    Build high-level insight cards based on KPIs and grouped metrics.
    Each insight card:
    {
        "title": str,
        "detail": str,
        "severity": "good" | "warning" | "bad"
    }
    """
    cards: List[Dict[str, Any]] = []

    by_campaign = grouped_metrics["by_campaign"]
    if not by_campaign.empty:
        # Top ROI campaign
        top_roi = by_campaign.sort_values("ROI", ascending=False).iloc[0]
        cards.append(
            {
                "title": f"Top ROI Campaign: {top_roi['Campaign_ID']}",
                "detail": (
                    f"ROI {top_roi['ROI']:.2f}, CTR {top_roi['CTR']*100:.2f}%, "
                    f"Channel: {top_roi['Channel_Used']}, Location: {top_roi['Location']}."
                ),
                "severity": "good",
            }
        )

        # Worst ROI campaign
        worst_roi = by_campaign.sort_values("ROI", ascending=True).iloc[0]
        acq = worst_roi["Acquisition_Cost"]
        acq_str = "N/A" if pd.isna(acq) else f"{acq:.2f}"

        cards.append(
            {
                "title": f"Underperforming Campaign: {worst_roi['Campaign_ID']}",
                "detail": (
                    f"ROI {worst_roi['ROI']:.2f} with Acquisition Cost {acq_str}. "
                    "Consider budget reallocation."
                ),
                "severity": "bad",
            }
        )


        # High engagement but low conversion
        high_engagement = by_campaign.sort_values(
            "Engagement_Score", ascending=False
        ).head(5)
        for _, row in high_engagement.iterrows():
            if row["Conversion_Rate"] < by_campaign["Conversion_Rate"].mean():
                cards.append(
                    {
                        "title": f"Engagement-Heavy Campaign: {row['Campaign_ID']}",
                            "detail": (
                            "High engagement but below-average conversion rate. "
                            "Consider improving landing page or call-to-action."
                        ),
                        "severity": "warning",
                    }
                )
                break

    # Anomaly summary card
    if anomalies:
        spikes = [a for a in anomalies if a["type"] == "spike"]
        drops = [a for a in anomalies if a["type"] == "drop"]
        cards.append(
            {
                "title": "Anomalies Detected",
                "detail": (
                    f"{len(spikes)} spikes and {len(drops)} drops detected in daily clicks "
                    "across campaigns. Investigate sudden changes."
                ),
                "severity": "warning",
            }
        )

    # Global CTR / ROI highlight
    cards.append(
        {
            "title": "Overall Performance Snapshot",
            "detail": (
                f"Total Impressions: {global_kpis['total_impressions']}, "
                f"Total Clicks: {global_kpis['total_clicks']}, "
                f"CTR: {global_kpis['ctr']*100:.2f}%, "
                f"Avg ROI: {global_kpis['avg_roi']:.2f}."
            ),
            "severity": "good",
        }
    )

    return cards
