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
    PageBreak,
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

from src.config import REPORTS_DIR


def _safe_number(val) -> str:
    """Format numbers safely, avoid showing 'nan'."""
    if isinstance(val, float) and math.isnan(val):
        return "N/A"
    return f"{val:.2f}" if isinstance(val, float) else str(val)


def build_report(
    global_kpis: Dict[str, Any],
    insight_cards: List[Dict[str, Any]],
    chart_paths: Dict[str, Path],
    narrative: str,
    output_filename: str = "report.pdf",
) -> Path:
    """
    Build a symmetric, nicely structured PDF report using ReportLab.
    """
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    output_path = REPORTS_DIR / output_filename

    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        rightMargin=1.5 * cm,
        leftMargin=1.5 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm,
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "TitleCenter",
        parent=styles["Title"],
        alignment=1,
        spaceAfter=20,
    )
    subtitle_style = ParagraphStyle(
        "SubtitleCenter",
        parent=styles["Heading2"],
        alignment=1,
        spaceAfter=10,
    )
    section_title_style = ParagraphStyle(
        "SectionTitle",
        parent=styles["Heading1"],
        alignment=1,
        spaceAfter=12,
    )
    h3_style = ParagraphStyle(
        "H3",
        parent=styles["Heading3"],
        spaceAfter=6,
    )
    normal = styles["BodyText"]

    story: List[Any] = []
    story.append(Paragraph("Campaign CoPilot", title_style))
    story.append(
        Paragraph("Automated AI-Generated Marketing Performance Report", subtitle_style)
    )
    story.append(Spacer(1, 0.8 * cm))
    highlights = [
        f"Total Impressions: {global_kpis['total_impressions']:,}",
        f"Total Clicks: {global_kpis['total_clicks']:,}",
        f"CTR: {global_kpis['ctr']*100.0:.2f}%",
    ]

    story.append(Paragraph("Key Highlights", section_title_style))
    story.append(Spacer(1, 0.2 * cm))

    for h in highlights:
        story.append(Paragraph(h, normal))
        story.append(Spacer(1, 0.1 * cm))

    story.append(Spacer(1, 1.0 * cm))
    story.append(PageBreak())
    story.append(Paragraph("Performance KPI Dashboard", section_title_style))
    story.append(Spacer(1, 0.4 * cm))

    kpi_cards = [
        ("Total Impressions", f"{global_kpis['total_impressions']:,}"),
        ("Total Clicks", f"{global_kpis['total_clicks']:,}"),
        ("CTR", f"{global_kpis['ctr']*100.0:.2f}%"),
        ("Avg ROI", _safe_number(global_kpis["avg_roi"])),
        ("Avg Conversion Rate", _safe_number(global_kpis["avg_conversion_rate"])),
        ("Avg Acquisition Cost", _safe_number(global_kpis["avg_acquisition_cost"])),
    ]

    kpi_rows = []
    row = []
    for i, (label, value) in enumerate(kpi_cards, start=1):
        cell_html = f"<b>{label}</b><br/>{value}"
        row.append(Paragraph(cell_html, normal))
        if i % 3 == 0:
            kpi_rows.append(row)
            row = []
    if row:
        while len(row) < 3:
            row.append(Paragraph("", normal))
        kpi_rows.append(row)

    kpi_table = Table(
        kpi_rows,
        colWidths=[5.2 * cm, 5.2 * cm, 5.2 * cm],
        hAlign="CENTER",
    )
    kpi_table.setStyle(
        TableStyle(
            [
                ("BOX", (0, 0), (-1, -1), 1, colors.grey),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("BACKGROUND", (0, 0), (-1, -1), colors.whitesmoke),
            ]
        )
    )
    story.append(kpi_table)
    story.append(Spacer(1, 0.8 * cm))

    story.append(Paragraph("Insight Cards", section_title_style))
    story.append(Spacer(1, 0.3 * cm))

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
            [Paragraph(f"<b>{card['title']}</b>", normal)],
            [Paragraph(card["detail"], normal)],
        ]
        box_table = Table(box_data, colWidths=[16 * cm])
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
    story.append(PageBreak())
    story.append(Paragraph("Visual Performance Trends", section_title_style))
    story.append(Spacer(1, 0.5 * cm))

    chart_items = list(chart_paths.items())
    chart_rows: List[List[Any]] = []
    row: List[Any] = []

    for i, (name, path) in enumerate(chart_items, start=1):
        chart_title = Paragraph(name.replace("_", " ").title(), h3_style)
        img = Image(str(path), width=8 * cm, height=5 * cm)
        cell_flow = [chart_title, Spacer(1, 0.1 * cm), img]
        row.append(cell_flow)
        if i % 2 == 0:
            chart_rows.append(row)
            row = []
    if row:
        while len(row) < 2:
            row.append([])
        chart_rows.append(row)

    chart_table = Table(
        chart_rows,
        colWidths=[8.5 * cm, 8.5 * cm],
        hAlign="CENTER",
    )
    chart_table.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    story.append(chart_table)

    story.append(PageBreak())
    story.append(Paragraph("AI-Generated Narrative", section_title_style))
    story.append(Spacer(1, 0.4 * cm))

    narrative_style = ParagraphStyle(
        "Narrative",
        parent=normal,
        leading=14,
    )
    story.append(Paragraph(narrative.replace("\n", "<br/>"), narrative_style))
    story.append(Spacer(1, 1.0 * cm))

    footer = Paragraph(
        "<font size=9>Report generated automatically by Campaign CoPilot</font>", normal
    )
    story.append(footer)

    doc.build(story)
    return output_path