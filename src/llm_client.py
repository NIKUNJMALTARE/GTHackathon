import json
from typing import Dict, Any

import google.generativeai as genai

from src.config import GEMINI_API_KEY, GEMINI_MODEL_NAME


def generate_narrative(
    context: Dict[str, Any], persona: str = "CMO", language: str = "English"
) -> str:
    """
    Generate narrative using Gemini Pro.
    Fallback text provided if API key not found.
    """

    prompt = f"""
You are a senior marketing data analyst.

Persona: {persona}
Language: {language}

You are given JSON data describing marketing campaign performance:

{json.dumps(context, indent=2)}

Using only the numbers and facts from this JSON:

1) Write a short executive overview (4–6 sentences).
2) Provide 3–5 bullet insights.
3) Provide 3 next recommended actions.
4) Do NOT invent external causes (weather, competitors, holidays).
5) If something cannot be concluded from data, say 'Needs further investigation.'

Return content in clean readable text, no markdown formatting.
"""

    # Fallback mode if no key is set
    if not GEMINI_API_KEY:
        return (
            "Executive Summary (API key not set):\n"
            f"- Total impressions: {context['global_kpis']['total_impressions']}\n"
            f"- Total clicks: {context['global_kpis']['total_clicks']}\n"
            f"- CTR: {context['global_kpis']['ctr']*100.0:.2f}%\n"
            "Please add GEMINI_API_KEY to enable narrative generation."
        )

    try:
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel(GEMINI_MODEL_NAME)
        response = model.generate_content(prompt)
        return response.text.strip()

    except Exception as exc:
        return (
            "Executive Summary (LLM call failed):\n"
            f"Error: {exc}\n"
            f"Total impressions: {context['global_kpis']['total_impressions']}, "
            f"Total clicks: {context['global_kpis']['total_clicks']}, "
            f"CTR: {context['global_kpis']['ctr']*100.0:.2f}%.\n"
        )
