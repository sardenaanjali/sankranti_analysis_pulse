# Sankranthi Pulse 🌾

> Evidence-first planning intelligence system for the Sankranthi and Pongal 2027 season across five South Indian states.

[![Python Version](https://img.shields.io/badge/python-3.10%252B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/streamlit-dashboard-orange.svg)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/langchain-LCEL-green.svg)](https://www.langchain.com/)
[![Gemini AI](https://img.shields.io/badge/gemini-3.8--flash-purple.svg)](https://ai.google.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🌟 Project Overview

**Sankranthi Pulse** provides a robust, evidence-first planning intelligence framework for evaluating cultural, business, and harvesting sentiment during the Sankranthi and Pongal festival season across five South Indian states: **Andhra Pradesh, Telangana, Tamil Nadu, Kerala, and Karnataka**.

The system strictly separates ground observations, analytical interpretations, and operational preparation decisions. Utilizing a curated evidence registry alongside Google Gemini and LangChain, it generates structured assessments accessible via both a powerful CLI tool and an interactive Streamlit dashboard.

---

## 🗺️ States Covered

- **Andhra Pradesh** (Pedda Panduga / Makara Sankranthi)
- **Telangana** (Sankranthi / Bhogi / Kanuma)
- **Tamil Nadu** (Thai Pongal / Mattu Pongal / Kaanum Pongal)
- **Kerala** (Makara Sankranthi / Makaravilakku)
- **Karnataka** (Makara Sankranthi / Ellu-Bella Harvest)

---

## 🎯 Project Objectives

- **Unbiased Multi-State Evaluation:** Assess cultural, business, and harvesting trends across all five South Indian states without forced rankings.
- **Decoupled Intelligence:** Separate dated ground evidence from conditional planning outlooks.
- **Strict Source Verification:** Maintain rigorous source tracking via a curated snapshot registry and Gemini grounding metadata.
- **Granular Coverage:** Deliver 15 distinct state-perspective assessments alongside a unified South India regional consolidation.
- **Interactive Exploration:** Provide an intuitive Streamlit dashboard for exploring regional data, filtering evidence registries, and adjusting readiness checklists.

---

## 🛠️ Technologies Used

- **Python** (3.10+)
- **Google Gemini AI** (`gemini-3.8-flash`)
- **LangChain** (`langchain-core`, `langchain-google-genai`, `langchain-tavily`)
- **Pydantic** (Rigorous structured schema validation & parsing)
- **Streamlit** (Interactive web dashboard)
- **Pandas** (Tabular data aggregation & CSV exports)
- **Development & Quality Assurance:** Pytest, Ruff, MyPy, and Bandit (Testing, linting, type checking, and security scanning)

---

## ⚙️ Project Workflow

1. **Load Curated Registry:** Ingest dated evidence records, regional business hubs, and reference websites from local storage (`data/`).
2. **Execute CoT Analysis:** Run state-level analysis across cultural, business, and harvesting perspectives using offline snapshots or live Gemini + LangChain structured-output chains.
3. **Live Search Enrichment:** Fetch real-time market signals via Tavily Search with automatic DuckDuckGo fallbacks.
4. **Structured Validation:** Validate all 15 state-perspective assessments and generate a consolidated South India report using Pydantic schemas.
5. **Export & Visualize:** Export structured JSON reports and tabular CSV summaries, and explore them interactively via the Streamlit dashboard (`dashboard.py`).

---

## 🚀 Getting Started & How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/sardenaanjali/sankranti_analysis_pulse.git
cd sankranti_analysis_pulse
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv .venv

# On Windows:
.venv\Scripts\Activate.ps1

# On macOS/Linux:
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy `.env.example` to `.env` in your project folder and add your API keys:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.8-flash
TAVILY_API_KEY=your_tavily_api_key_here
```

> **Security Note:** `.env` is excluded via `.gitignore`—never upload your API keys to GitHub.

### 5. Run the CLI Pipeline

```bash
python main.py
```

### 6. Launch the Interactive Dashboard

```bash
streamlit run dashboard.py
```

---

## 📂 Project Outputs

The pipeline generates:

- **`report.json` / `sample_output.json`:** Structured season reports containing dated evidence and assessments.
- **CSV Exports:** Tabular summaries for spreadsheet analysis.
- **15 State-Perspective Assessments:** Granular breakdowns covering rationale, conditional outlooks, limitations, opportunities, risks, and preparation.
- **South India Regional Consolidation:** Macro summary of common business trends, agricultural yields, and overall festival sentiment.

---

## ⚠️ Important Note

This dataset represents a pre-festival snapshot rather than a live news feed or a representative survey of public opinion. Cells marked as *Insufficient Data* indicate a lack of current-season evidence while still providing conditional planning outlooks without claiming actual post-festival outcomes.

---

## 🚀 Future Enhancements

- Expand curated evidence coverage for states and perspectives currently marked as Insufficient Data.
- Automate verification workflows for candidate evidence gathered via Google Search grounding.
- Integrate regional language news sources across Telugu, Tamil, Kannada, and Malayalam.
- Add post-festival outcome tracking to compare January actuals against pre-season conditional outlooks.

---

## 👤 Author

**Sardena Anjali**