# Campaign CoPilot: The Automated Insight Engine
### Tagline: A 1-click analytics pipeline that converts raw marketing campaign CSVs into persona-based, executive-ready PDF insight reports with AI-generated narratives and action recommendations in under 60 seconds.

---

## 1. The Problem (Real World Scenario)

**Context:**  
Marketing and AdTech Account Managers spend **4–6 hours every week** manually creating Weekly Performance Reports. They download CSVs, build charts in Excel, write insights, and design PPT/PDF documents for clients.

**The Pain Point:**  
This workflow is slow, repetitive, and error-prone. If a campaign begins wasting budget, it may take days for anyone to notice, resulting in financial loss and delayed optimization.

**My Solution:**  
I built **Campaign CoPilot**, a fully automated reporting engine. Upload a raw CSV file and within **less than a minute**, receive an executive-ready PDF report containing metrics, charts, insights, and recommendations.

---

## 2. Expected End Result

### For the User:

| Step | Description |
|-------|-------------|
| **Input** | Upload a marketing campaign CSV |
| **Action** | Click “Generate Report” and wait 60 seconds |
| **Output** | Receive a formatted PDF report containing: |

### Includes
- 📈 Performance charts (CTR, ROI, channel performance, time-series trends)
- 📌 Insight cards (Top campaigns, weak performers, optimization alerts)
- 🤖 AI-generated narrative (persona-based: CMO or Performance Marketer)
- 🧠 “What-If” budget reallocation recommendations

---

## 3. Technical Approach

I focused on building a **real, production-style ETL analytics pipeline** rather than a basic script.

### System Architecture:
- **Ingestion:** CSV uploaded through CLI/Streamlit and validated
- **Metric Engine:** Pandas processing for KPIs & grouped aggregations
- **Insight Logic:** Rule-based highlight engine + statistical anomaly detection (mean ± 2σ)
- **Generative AI (Analyst Layer):**
  - Prompted LLM using structured JSON metrics
  - Persona-based narrative for readable insights
  - Strict instruction for data-grounded summaries
- **Reporting Engine:** HTML template rendered into polished PDF using **WeasyPrint**
- **Optional:** Multilingual summary generation (English + Hindi)

---

## 4. Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python |
| Data Engine | Pandas |
| Visualization | Matplotlib |
| AI Model | GPT-4o / Gemini |
| PDF Builder | WeasyPrint |
| Interface | Streamlit / CLI |

---

## 5. Challenges & Learnings

### **Challenge 1: Ensuring Insight Accuracy**
**Issue:** AI occasionally generated speculative reasoning not grounded in data.  
**Solution:** Structured JSON context + strict prompting:  
> “Use only supplied data. If unknown, state ‘insufficient data’.”

### **Challenge 2: PDF Design & Styling**
**Issue:** Layout consistency and chart placement inside PDF.  
**Solution:** Full HTML/CSS templating before converting to PDF for pixel-perfect visuals.

---

## 6. Visual Proof
📍 KPI table preview  
📍 Bar & line performance charts  
📍 Insight severity cards  
📍 PDF Report final page with AI summary  

*(Images to be added here)*

---

## 7. How to Run

```bash
# 1. Clone Repository
git clone https://github.com/username/campaign-copilot.git
cd campaign-copilot

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add API Key
export OPENAI_API_KEY="your_key_here"

# 4. Generate report
python main.py --input data/sample.csv --persona "CMO" --language "English"

# PDF saved at:
output/report.pdf