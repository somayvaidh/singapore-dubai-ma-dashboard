import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# PAGE SETTINGS
# -----------------------------
st.set_page_config(
    page_title="Singapore vs Dubai M&A Dashboard",
    layout="wide"
)

# -----------------------------
# LOAD DATA
# -----------------------------
volume = pd.read_csv("ma_deal_volume_value.csv")
sector = pd.read_csv("ma_sector_breakdown.csv")
valuation = pd.read_csv("ma_valuation_multiples.csv")
deal_type = pd.read_csv("ma_deal_type.csv")
regulatory = pd.read_csv("ma_regulatory_index.csv")

# -----------------------------
# TITLE
# -----------------------------
st.title("📊 Singapore vs Dubai M&A Dashboard")
st.markdown("Executive comparison of M&A activity, sector mix, valuation trends and regulatory attractiveness.")

st.divider()

# -----------------------------
# KPI CARDS
# -----------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Singapore Deal Value",
    f"${volume.iloc[-1]['Singapore_Deal_Value_USD_bn']:.1f}B"
)

col2.metric(
    "Dubai Deal Value",
    f"${volume.iloc[-1]['Dubai_UAE_Deal_Value_USD_bn']:.1f}B"
)

col3.metric(
    "Singapore Deal Count",
    int(volume.iloc[-1]['Singapore_Deal_Count'])
)

col4.metric(
    "Dubai Deal Count",
    int(volume.iloc[-1]['Dubai_UAE_Deal_Count'])
)

st.divider()

# -----------------------------
# DEAL VALUE TREND
# -----------------------------
st.subheader("📈 M&A Deal Value Trend")

trend_df = volume.melt(
    id_vars="Year",
    value_vars=[
        "Singapore_Deal_Value_USD_bn",
        "Dubai_UAE_Deal_Value_USD_bn"
    ],
    var_name="Region",
    value_name="Deal Value (USD bn)"
)

fig1 = px.line(
    trend_df,
    x="Year",
    y="Deal Value (USD bn)",
    color="Region",
    markers=True,
)

st.plotly_chart(fig1, use_container_width=True)

# -----------------------------
# DEAL COUNT TREND
# -----------------------------
st.subheader("📊 Deal Count Trend")

count_df = volume.melt(
    id_vars="Year",
    value_vars=[
        "Singapore_Deal_Count",
        "Dubai_UAE_Deal_Count"
    ],
    var_name="Region",
    value_name="Deal Count"
)

fig2 = px.bar(
    count_df,
    x="Year",
    y="Deal Count",
    color="Region",
    barmode="group"
)

st.plotly_chart(fig2, use_container_width=True)

# -----------------------------
# SECTOR BREAKDOWN
# -----------------------------
st.subheader("🏢 Sector Breakdown")

fig3 = px.bar(
    sector,
    x="Sector",
    y=[
        "Singapore_Value_USD_bn",
        "Dubai_UAE_Value_USD_bn"
    ],
    barmode="group"
)

st.plotly_chart(fig3, use_container_width=True)

# -----------------------------
# VALUATION MULTIPLES
# -----------------------------
st.subheader("💰 EV / EBITDA Multiples")

fig4 = px.bar(
    valuation,
    x="Sector",
    y=[
        "Singapore_EV_EBITDA_x",
        "Dubai_UAE_EV_EBITDA_x",
        "Global_Median_EV_EBITDA_x"
    ],
    barmode="group"
)

st.plotly_chart(fig4, use_container_width=True)

# -----------------------------
# DEAL TYPE MIX
# -----------------------------
st.subheader("📑 Deal Type Mix")

fig5 = px.bar(
    deal_type,
    x="Deal_Type",
    y=[
        "Singapore_pct",
        "Dubai_UAE_pct"
    ],
    barmode="group"
)

st.plotly_chart(fig5, use_container_width=True)

# -----------------------------
# REGULATORY COMPARISON
# -----------------------------
st.subheader("⚖️ Regulatory Environment")

fig6 = px.bar(
    regulatory,
    x="Indicator",
    y=[
        "Singapore_Score",
        "Dubai_UAE_Score"
    ],
    barmode="group"
)

st.plotly_chart(fig6, use_container_width=True)

# -----------------------------
# DATA TABLES
# -----------------------------
with st.expander("View Raw Data"):
    st.write("Deal Volume")
    st.dataframe(volume)

    st.write("Sector Breakdown")
    st.dataframe(sector)

    st.write("Valuation Multiples")
    st.dataframe(valuation)

    st.write("Deal Type")
    st.dataframe(deal_type)

    st.write("Regulatory Index")
    st.dataframe(regulatory)

