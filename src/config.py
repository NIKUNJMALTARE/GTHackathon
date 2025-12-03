import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
CHARTS_DIR = BASE_DIR / "charts"
OUTPUT_DIR = BASE_DIR / "output"
REPORTS_DIR = OUTPUT_DIR / "reports"

for _dir in (DATA_DIR, CHARTS_DIR, OUTPUT_DIR, REPORTS_DIR):
    _dir.mkdir(parents=True, exist_ok=True)

REQUIRED_COLUMNS = [
    "Campaign_ID", "Company", "Campaign_Type", "Target_Audience", "Duration",
    "Channel_Used", "Conversion_Rate", "Acquisition_Cost", "ROI", "Location",
    "Language", "Clicks", "Impressions", "Engagement_Score", "Customer_Segment", "Date"
]

# Gemini config
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL_NAME = "models/text-bison-001"
