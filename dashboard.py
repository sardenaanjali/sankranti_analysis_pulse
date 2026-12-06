import json
from pathlib import Path
from typing import Any, Dict, Optional
from urllib.parse import urlparse

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Sankranthi Pulse Dashboard",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)


def _is_valid_url(url: str) -> bool:
    try:
        parsed = urlparse(url.strip())
        return parsed.scheme in ("http", "https") and bool(parsed.netloc)
    except Exception:
        return False


@st.cache_data(ttl=300)
def load_report_data(file_path: str = "sample_output.json") -> Optional[Dict[str, Any]]:
    """Safely loads and parses JSON report data."""
    path = Path(file_path)
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        st.error(f"Error reading report file: {exc}")
        return None


st.title("🌾 Sankranthi Pulse Dashboard")
st.caption("Evidence-First Planning Intelligence for the South Indian Festival Season (AP, TS, TN, KL, KA)")

data = load_report_data()

if not data:
    st.warning("No valid sample_output.json found. Run python main.py first to generate the dataset.")
    st.stop()

st.sidebar.title("Navigation")
app_mode = st.sidebar.radio(
    "Select View",
    [
        "🗺️ State-by-State Analysis",
        "📊 Comparative Matrix",
        "🌾 Readiness & Economic Planner",
        "🔍 Chain-of-Thought Inspector",
    ],
)

states_list = data.get("state_wise_analysis", [])

if app_mode == "🗺️ State-by-State Analysis":
    st.header("State-Wise Cultural, Business & Harvesting Breakdown")

    if not states_list:
        st.info("No state-level records available.")
        st.stop()

    state_names = [s.get("state", "Unknown") for s in states_list]
    selected_state = st.selectbox("Select South Indian State:", state_names)
    state_data = next((s for s in states_list if s.get("state") == selected_state), None)

    if state_data:
        col1, col2 = st.columns([2, 1])

        with col1:
            st.subheader(f"Festival Variant: {state_data.get('festival_variant', 'Sankranthi')}")

            with st.expander("🏛️ Key Business & Agri Hubs", expanded=True):
                for hub in state_data.get("key_business_regions", []):
                    st.markdown(f"- {hub}")

            with st.expander("💬 Cultural Sentiment & Consumer Mood", expanded=True):
                st.write(state_data.get("cultural_sentiment", "N/A"))

            with st.expander("📈 Business & Retail Sentiment", expanded=True):
                st.write(state_data.get("business_sentiment", "N/A"))

            with st.expander("🌾 Harvesting & Rural Liquidity Outlook", expanded=True):
                st.write(state_data.get("harvesting_sentiment", "N/A"))

        with col2:
            st.subheader("🌐 Regional Sentiment Sources")
            sources = state_data.get("sentiment_websites", [])
            if sources:
                for src in sources:
                    name = src.get("website_name", "Source")
                    url = src.get("url", "")
                    focus = src.get("data_focus", "N/A")
                    with st.container(border=True):
                        st.markdown(f"**{name}**")
                        if _is_valid_url(url):
                            st.markdown(f"[{url}]({url})")
                        st.caption(f"Focus: {focus}")
            else:
                st.info("No external sources recorded for this state.")

elif app_mode == "📊 Comparative Matrix":
    st.header("South India Multi-State Comparative Matrix")

    matrix_rows = [
        {
            "State": s.get("state"),
            "Festival Variant": s.get("festival_variant"),
            "Cultural Mood": s.get("cultural_sentiment"),
            "Business Outlook": s.get("business_sentiment"),
            "Harvest Outlook": s.get("harvesting_sentiment"),
        }
        for s in states_list
    ]

    df_matrix = pd.DataFrame(matrix_rows)
    st.dataframe(df_matrix, use_container_width=True, hide_index=True)

    st.subheader("🌐 Unified South India Regional Consolidation")
    consolidated = data.get("consolidated_summary", {})
    st.info(f"**Overall Regional Mood:** {consolidated.get('overall_regional_mood', 'N/A')}")

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("#### 🚀 Top Performing Sectors")
        for sec in consolidated.get("top_performing_sectors", []):
            st.markdown(f"- {sec}")

    with col_b:
        st.markdown("#### ⚙️ Key Economic Drivers")
        for drv in consolidated.get("key_economic_drivers", []):
            st.markdown(f"- {drv}")

elif app_mode == "🌾 Readiness & Economic Planner":
    st.header("Readiness & Sectoral Surge Planner")
    sector_growth = st.slider("Select Expected Festive Retail Surge (%)", 5, 40, 18)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Estimated Rural Liquidity Boost", f"+{sector_growth + 4}%", "Paddy & MSP Payouts")
    with col2:
        st.metric("Estimated Gold & Jewelry Surge", f"+{sector_growth}%", "Bullion & Retail")
    with col3:
        st.metric("Transit & Tourism Influx", f"+{sector_growth - 2}%", "Intercity Migration")

    st.subheader("✅ Actionable Readiness Checklist")
    checklist_items = [
        "Monitor eNAM and APMC mandi arrivals for paddy, turmeric, and cotton prices.",
        "Track rural two-wheeler and gold financing disbursements across AP & Telangana.",
        "Verify sugarcane crushing season yield reports in Tamil Nadu and Karnataka.",
        "Monitor Sabarimala pilgrimage occupancy and Kochi spice auction trends in Kerala.",
    ]
    for item in checklist_items:
        st.checkbox(item, value=True)

elif app_mode == "🔍 Chain-of-Thought Inspector":
    st.header("Gemini Chain-of-Thought (CoT) Reasoning Log")
    cot_text = data.get("chain_of_thought_reasoning", "No CoT reasoning recorded.")
    st.text_area("Detailed CoT Trace (Subtasks A, B, C & D)", cot_text, height=350)