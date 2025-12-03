from typing import Dict, Any, List

import pandas as pd


def _df_head_to_dict(df: pd.DataFrame, cols: List[str], n: int = 5):
    subset_cols = [c for c in cols if c in df.columns]
    return df[subset_cols].head(n).to_dict(orient="records")


def build_context(
    global_kpis: Dict[str, Any],
    grouped_metrics: Dict[str, pd.DataFrame],
    insight_cards: List[Dict[str, Any]],
    anomalies: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    Build a compact JSON-serializable context object for the LLM.
    """
    by_campaign = grouped_metrics["by_campaign"]
    by_channel = grouped_metrics["by_channel"]
    by_location = grouped_metrics["by_location"]

    context: Dict[str, Any] = {
        "global_kpis": global_kpis,
        "top_campaigns_by_roi": _df_head_to_dict(
            by_campaign.sort_values("ROI", ascending=False),
            ["Campaign_ID", "ROI", "CTR", "Channel_Used", "Location"],
        ),
        "top_campaigns_by_ctr": _df_head_to_dict(
            by_campaign.sort_values("CTR", ascending=False),
            ["Campaign_ID", "CTR", "ROI", "Channel_Used", "Location"],
        ),
        "channels_summary": _df_head_to_dict(
            by_channel.sort_values("ROI", ascending=False),
            ["Channel_Used", "ROI", "CTR", "Conversion_Rate", "Acquisition_Cost"],
        ),
        "locations_summary": _df_head_to_dict(
            by_location.sort_values("ROI", ascending=False),
            ["Location", "ROI", "CTR", "Conversion_Rate"],
        ),
        "insight_cards": insight_cards,
        "anomalies": anomalies[:20],  # limit to avoid overly long prompts
    }

    return context
