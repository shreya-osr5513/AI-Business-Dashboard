import streamlit as st
import plotly.express as px
import pandas as pd
from src.data_loader import load_data
from src.analysis import get_kpis
from src.ai_insights import generate_insights

st.set_page_config(page_title="AI Business Dashboard", layout="wide")

st.title("AI Business Dashboard")

# =========================
# 🎨 COLOR CONFIG
# =========================
CATEGORY_COLORS = {
    "Furniture": "#66c2a5",
    "Office Supplies": "#fc8d62",
    "Technology": "#8da0cb"
}

REGION_COLORS = {
    "Central": "#e63946",
    "East": "#f4a261",
    "South": "#2a9d8f",
    "West": "#9d4edd"
}

# =========================
# LOAD DATA
# =========================
df = load_data()

# =========================
# SIDEBAR FILTERS
# =========================
st.sidebar.title("Filters")

region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + list(df["Region"].unique())
)

category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + list(df["Category"].unique())
)

# =========================
# APPLY FILTERS
# =========================
filtered_df = df.copy()

if region != "All":
    filtered_df = filtered_df[filtered_df["Region"] == region]

if category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == category]

# =========================
# KPIs
# =========================
kpis = get_kpis(filtered_df)

col1, col2, col3 = st.columns(3)

col1.metric("Revenue", f"${kpis['revenue']:.2f}")
col2.metric("Profit", f"${kpis['profit']:.2f}")
col3.metric("Top Category", kpis["top_category"])

st.markdown("---")

# =========================
# SALES TREND
# =========================
st.subheader("Sales Trend")

filtered_df["Order Date"] = pd.to_datetime(filtered_df["Order Date"], errors="coerce")

monthly_trend = (
    filtered_df
    .groupby(filtered_df["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
    .reset_index()
)

monthly_trend["Order Date"] = monthly_trend["Order Date"].astype(str)

fig = px.line(
    monthly_trend,
    x="Order Date",
    y="Sales",
    title="Monthly Sales Trend",
    markers=True
)

fig.update_layout(hovermode="x unified")

st.plotly_chart(fig, use_container_width=True)

# =========================
# CATEGORY SALES
# =========================
st.subheader("Category Sales")

if category != "All":
    selected_color = CATEGORY_COLORS.get(category, "#1f77b4")

    category_df = filtered_df.groupby("Category")["Sales"].sum().reset_index()

    fig = px.bar(
        category_df,
        x="Category",
        y="Sales",
        color_discrete_sequence=[selected_color],
        title="Category Sales"
    )
else:
    category_df = df.groupby("Category")["Sales"].sum().reset_index()

    fig = px.bar(
        category_df,
        x="Category",
        y="Sales",
        color="Category",
        color_discrete_map=CATEGORY_COLORS,
        title="Category Sales"
    )

st.plotly_chart(fig, use_container_width=True)

# =========================
# PROFIT BY REGION
# =========================
st.subheader("Profit by Region")

if region != "All":
    selected_color = REGION_COLORS.get(region, "#1f77b4")

    region_df = filtered_df.groupby("Region")["Profit"].sum().reset_index()

    fig = px.bar(
        region_df,
        x="Region",
        y="Profit",
        color_discrete_sequence=[selected_color],
        title="Profit by Region"
    )
else:
    region_df = df.groupby("Region")["Profit"].sum().reset_index()

    fig = px.bar(
        region_df,
        x="Region",
        y="Profit",
        color="Region",
        color_discrete_map=REGION_COLORS,
        title="Profit by Region"
    )

st.plotly_chart(fig, use_container_width=True)

# =========================
# AI INSIGHTS
# =========================
st.markdown("---")

st.subheader("AI Business Insights")

if st.button("Generate Insights"):
    with st.spinner("Analyzing data..."):
        insights = generate_insights(kpis)

    st.success("Insights Generated")

    if insights:
        st.write(insights)
    else:
        st.warning("No insights found")