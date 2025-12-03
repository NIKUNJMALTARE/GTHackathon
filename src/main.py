import argparse
from pathlib import Path

from src import ingest
from src import metrics
from src import anomalies as anomalies_mod
from src import insights as insights_mod
from src import charts_gen
from src import context_builder
from src import llm_client
from src import pdf_builder
from src.config import DATA_DIR


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Campaign CoPilot – PDF Insight Generator"
    )
    parser.add_argument(
        "--input",
        type=str,
        default=str(DATA_DIR / "sample.csv"),
        help="Path to input CSV file",
    )
    parser.add_argument(
        "--persona",
        type=str,
        default="CMO",
        help="Persona for narrative (e.g., 'CMO', 'Performance Marketer')",
    )
    parser.add_argument(
        "--language",
        type=str,
        default="English",
        help="Language for narrative",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="report.pdf",
        help="Output PDF filename",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    csv_path = Path(args.input)

    print(f"[INFO] Loading data from {csv_path}...")
    df = ingest.load_data(csv_path)

    print("[INFO] Computing KPIs...")
    global_kpis = metrics.compute_global_kpis(df)
    grouped_metrics = metrics.compute_grouped_metrics(df)

    print("[INFO] Detecting anomalies...")
    anomalies = anomalies_mod.detect_anomalies(df)

    print("[INFO] Building insight cards...")
    insight_cards = insights_mod.build_insight_cards(
        global_kpis, grouped_metrics, anomalies
    )

    print("[INFO] Generating charts...")
    chart_paths = charts_gen.generate_charts(df, grouped_metrics)

    print("[INFO] Building LLM context...")
    context = context_builder.build_context(
        global_kpis, grouped_metrics, insight_cards, anomalies
    )

    print(
        f"[INFO] Generating narrative for persona={args.persona}, language={args.language}..."
    )
    narrative = llm_client.generate_narrative(
        context, persona=args.persona, language=args.language
    )

    print("[INFO] Building PDF report...")
    output_path = pdf_builder.build_report(
        global_kpis=global_kpis,
        insight_cards=insight_cards,
        chart_paths=chart_paths,
        narrative=narrative,
        output_filename=args.output,
    )

    print(f"[SUCCESS] Report generated at: {output_path}")


if __name__ == "__main__":
    main()
