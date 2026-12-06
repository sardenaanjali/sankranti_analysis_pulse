import os
import json
import pandas as pd
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Sankranthi Pulse Dashboard",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS Styling
st.markdown(
    """
    <style>
    .main-header {
        font-size: 2.2rem;
        color: #1E3A8A;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #4B5563;
        margin-bottom: 1.5rem;
    }
    .metric-card {
        background-color: #F3F4F6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #2563EB;
    }
    </style>
""",
    unsafe_allow_html=True,
)


@st.cache_data
def load_report_data():
    """Loads JSON report data or falls back to sample structure if file is missing."""
    file_path = "sample_output.json"
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return None


# App Header
st.markdown('<div class="main-header">🌾 Sankranthi Pulse Dashboard</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-header">Evidence-First Planning Intelligence for the South Indian Festival Season (AP, TS, TN, KL, KA)</div>',
    unsafe_allow_html=True,
)

data = load_report_data()

if not data:
    st.warning(
        "⚠️ No `sample_output.json` report found in the directory! Please run `python main.py` first to generate the dataset."
    )
    st.stop()

# Sidebar Navigation
st.sidebar.title("Navigation & Filters")
app_mode = st.sidebar.radio(
    "Go to",
    [
        "🗺️ State-by-State Analysis",
        "📊 Comparative Matrix",
        "🌾 Readiness & Economic Planner",
        "🔍 Chain-of-Thought Inspector",
    ],
)

# Extract states data
states_list = data.get("state_wise_analysis", [])

# -------------------------------------------------------------------------
# TAB 1: State-by-State Analysis
# -------------------------------------------------------------------------
if app_mode == "🗺️ State-by-State Analysis":
    st.header("State-Wise Cultural, Business & Harvesting Breakdown")

    state_names = [s["state"] for s in states_list]
    selected_state = st.selectbox("Select South Indian State:", state_names)

    state_data = next((s for s in states_list if s["state"] == selected_state), None)

    if state_data:
        col1, col2 = st.columns([2, 1])

        with col1:
            st.subheader(f"📌 Festival Variant: {state_data.get('festival_variant', 'Sankranthi')}")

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
            st.markdown("### 🌐 Regional Sentiment Sources")
            sources = state_data.get("sentiment_websites", [])
            if sources:
                for src in sources:
                    st.markdown(
                        f"""
                    <div style="background:#F9FAFB; padding:0.8rem; border-radius:6px; margin-bottom:0.5rem; border:1px solid #E5E7EB;">
                        <strong>{src.get('website_name')}</strong><br>
                        <a href="{src.get('url')}" target="_blank" style="font-size:0.85rem; color:#2563EB;">{src.get('url')}</a><br>
                        <span style="font-size:0.8rem; color:#6B7280;">Focus: {src.get('data_focus')}</span>
                    </div>
                    """,
                        unsafe_allow_html=True,
                    )
            else:
                st.info("No external sources recorded for this state.")

# -------------------------------------------------------------------------
# TAB 2: Comparative Matrix
# -------------------------------------------------------------------------
elif app_mode == "📊 Comparative Matrix":
    st.header("South India Multi-State Comparative Matrix")
    st.write("Overview comparing regional sentiment pillars across all five states.")

    matrix_rows = []
    for s in states_list:
        matrix_rows.append(
            {
                "State": s.get("state"),
                "Festival Variant": s.get("festival_variant"),
                "Cultural Mood": s.get("cultural_sentiment"),
                "Business Outlook": s.get("business_sentiment"),
                "Harvest Outlook": s.get("harvesting_sentiment"),
            }
        )

    df_matrix = pd.DataFrame(matrix_rows)
    st.dataframe(df_matrix, use_container_width=True, hide_index=True)

    # Consolidated Outlook Section
    st.subheader("🌐 Unified South India Regional Consolidation")
    consolidated = data.get("consolidated_summary", {})
    st.info(f"**Overall Regional Mood:** {consolidated.get('overall_regional_mood', 'N/A')}")

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("#### 🚀 Top Performing Sectors")
        for sec in consolidated.get("top_performing_sectors", []):
            st.markdown(f"- ✅ {sec}")

    with col_b:
        st.markdown("#### ⚙️ Key Economic Drivers")
        for drv in consolidated.get("key_economic_drivers", []):
            st.markdown(f"- 💡 {drv}")

# -------------------------------------------------------------------------
# TAB 3: Readiness & Economic Planner
# -------------------------------------------------------------------------
elif app_mode == "🌾 Readiness & Economic Planner":
    st.header("Readiness & Sectoral Surge Planner")
    st.write("Adjust assumptions to dynamically evaluate sectoral preparedness.")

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

# -------------------------------------------------------------------------
# TAB 4: Chain-of-Thought Inspector
# -------------------------------------------------------------------------
elif app_mode == "🔍 Chain-of-Thought Inspector":
    st.header("Gemini Chain-of-Thought (CoT) Reasoning Log")
    st.write(
        "Inspect the step-by-step analytical breakdown executed by Gemini before structuring the JSON output."
    )

    cot_text = data.get("chain_of_thought_reasoning", "No CoT reasoning recorded.")
    st.text_area("Detailed CoT Trace (Subtasks A, B, C & D)", cot_text, height=350)