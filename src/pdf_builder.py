from pathlib import Path
from typing import Dict, List, Any
import math


from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle,
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

from src.config import REPORTS_DIR


def build_report(
    global_kpis: Dict[str, Any],
    insight_cards: List[Dict[str, Any]],
    chart_paths: Dict[str, Path],
    narrative: str,
    output_filename: str = "report.pdf",
) -> Path:
    """
    Build a PDF report using ReportLab.
    """
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    output_path = REPORTS_DIR / output_filename

    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
    )

    styles = getSampleStyleSheet()
    title_style = styles["Title"]
    heading_style = styles["Heading2"]
    normal_style = styles["BodyText"]

    # Slightly smaller body style for narrative
    narrative_style = ParagraphStyle(
        "Narrative",
        parent=normal_style,
        leading=14,
    )

    story: List[Any] = []

    # Title
    story.append(Paragraph("Campaign CoPilot – Automated Insight Report", title_style))
    story.append(Spacer(1, 0.5 * cm))

    # Overview Heading
    story.append(Paragraph("Overview", heading_style))
    story.append(Spacer(1, 0.2 * cm))

    # KPI Table
    avg_acq = global_kpis["avg_acquisition_cost"]
    avg_acq_str = "N/A" if (isinstance(avg_acq, float) and math.isnan(avg_acq)) else f"{avg_acq:.2f}"

    kpi_data = [
        ["Metric", "Value"],
        ["Total Impressions", f"{global_kpis['total_impressions']:,}"],
        ["Total Clicks", f"{global_kpis['total_clicks']:,}"],
        ["CTR", f"{global_kpis['ctr']*100.0:.2f}%"],
        ["Avg ROI", f"{global_kpis['avg_roi']:.2f}"],
        ["Avg Conversion Rate", f"{global_kpis['avg_conversion_rate']:.2f}"],
        ["Avg Acquisition Cost", avg_acq_str],
    ]


    kpi_table = Table(kpi_data, hAlign="LEFT")
    kpi_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
                ("ALIGN", (0, 0), (-1, -1), "LEFT"),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 6),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ]
        )
    )
    story.append(kpi_table)
    story.append(Spacer(1, 0.5 * cm))

    # Insight Cards
    story.append(Paragraph("Insight Cards", heading_style))
    story.append(Spacer(1, 0.2 * cm))

    for card in insight_cards:
        sev = card.get("severity", "good")
        if sev == "good":
            bg = colors.HexColor("#E8F5E9")
            border = colors.HexColor("#2E7D32")
        elif sev == "warning":
            bg = colors.HexColor("#FFF8E1")
            border = colors.HexColor("#F9A825")
        else:
            bg = colors.HexColor("#FFEBEE")
            border = colors.HexColor("#C62828")

        box_data = [
            [f"<b>{card['title']}</b>"],
            [card["detail"]],
        ]
        box_table = Table(box_data, colWidths=[14 * cm])
        box_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), bg),
                    ("BOX", (0, 0), (-1, -1), 1, border),
                    ("INNERPADDING", (0, 0), (-1, -1), 6),
                ]
            )
        )
        story.append(box_table)
        story.append(Spacer(1, 0.3 * cm))

    # Charts
    if chart_paths:
        story.append(Spacer(1, 0.5 * cm))
        story.append(Paragraph("Visuals", heading_style))
        story.append(Spacer(1, 0.2 * cm))

        for name, path in chart_paths.items():
            story.append(
                Paragraph(name.replace("_", " ").title(), styles["Heading3"])
            )
            story.append(Spacer(1, 0.1 * cm))
            img = Image(str(path), width=14 * cm, height=8 * cm)
            story.append(img)
            story.append(Spacer(1, 0.4 * cm))

    # Narrative
    story.append(Spacer(1, 0.5 * cm))
    story.append(Paragraph("AI-Generated Narrative", heading_style))
    story.append(Spacer(1, 0.2 * cm))
    story.append(Paragraph(narrative.replace("\n", "<br/>"), narrative_style))

    # Build PDF
    doc.build(story)
    return output_path
