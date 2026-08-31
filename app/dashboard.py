"""
Customer Segmentation Dashboard
--------------------------------
Interactive Streamlit app for exploring RFM-based customer segments.
Run with: streamlit run dashboard.py
"""

import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Customer Segmentation Dashboard", layout="wide")

SEGMENT_ORDER = ["Champions", "Loyal Customers", "At Risk", "Lost / Low-Value"]
SEGMENT_COLORS = {
    "Champions": "#2E86AB",
    "Loyal Customers": "#43AA8B",
    "At Risk": "#F18F01",
    "Lost / Low-Value": "#C73E1D",
}

SEGMENT_ACTIONS = {
    "Champions": "Reward with loyalty perks & early access. Use as advocates / referral sources.",
    "Loyal Customers": "Upsell & cross-sell campaigns. Nudge toward Champion tier with targeted offers.",
    "At Risk": "Win-back email campaigns with personalized discounts. Find out why they've slowed down.",
    "Lost / Low-Value": "Low-cost, broad re-engagement only. Deprioritize high-touch marketing spend.",
}


@st.cache_data
def load_data():
    df = pd.read_csv("../outputs/customer_segments.csv")
    return df


df = load_data()

st.title("📊 Customer Segmentation Dashboard")
st.caption(
    "RFM (Recency, Frequency, Monetary) + K-Means clustering on the UCI Online Retail dataset. "
    "Use the filters on the left to explore each segment."
)

# ---------------- Sidebar filters ----------------
st.sidebar.header("Filters")
selected_segments = st.sidebar.multiselect(
    "Segment", options=SEGMENT_ORDER, default=SEGMENT_ORDER
)

min_monetary, max_monetary = int(df["Monetary"].min()), int(df["Monetary"].max())
monetary_range = st.sidebar.slider(
    "Monetary range (£)", min_monetary, max_monetary, (min_monetary, max_monetary)
)

filtered = df[
    df["Segment"].isin(selected_segments)
    & df["Monetary"].between(monetary_range[0], monetary_range[1])
]

# ---------------- KPI row ----------------
col1, col2, col3, col4 = st.columns(4)
col1.metric("Customers (filtered)", f"{len(filtered):,}")
col2.metric("Total Revenue (filtered)", f"£{filtered['Monetary'].sum():,.0f}")
col3.metric("Avg Order Frequency", f"{filtered['Frequency'].mean():.1f}")
col4.metric("Avg Recency (days)", f"{filtered['Recency'].mean():.0f}")

st.divider()

# ---------------- Charts ----------------
left, right = st.columns(2)

with left:
    seg_counts = filtered["Segment"].value_counts().reindex(
        [s for s in SEGMENT_ORDER if s in selected_segments]
    )
    fig_pie = px.pie(
        values=seg_counts.values,
        names=seg_counts.index,
        color=seg_counts.index,
        color_discrete_map=SEGMENT_COLORS,
        title="Customer Count by Segment",
    )
    st.plotly_chart(fig_pie, use_container_width=True)

with right:
    seg_rev = filtered.groupby("Segment")["Monetary"].sum().reindex(
        [s for s in SEGMENT_ORDER if s in selected_segments]
    )
    fig_bar = px.bar(
        x=seg_rev.index,
        y=seg_rev.values,
        color=seg_rev.index,
        color_discrete_map=SEGMENT_COLORS,
        title="Total Revenue by Segment (£)",
        labels={"x": "Segment", "y": "Revenue (£)"},
    )
    st.plotly_chart(fig_bar, use_container_width=True)

fig_scatter = px.scatter_3d(
    filtered,
    x="Recency",
    y="Frequency",
    z="Monetary",
    color="Segment",
    color_discrete_map=SEGMENT_COLORS,
    opacity=0.6,
    title="Customers in RFM Space",
    height=600,
)
st.plotly_chart(fig_scatter, use_container_width=True)

# ---------------- Segment recommendations ----------------
st.divider()
st.subheader("Recommended Action per Segment")
for seg in [s for s in SEGMENT_ORDER if s in selected_segments]:
    with st.container(border=True):
        st.markdown(f"**{seg}** — {SEGMENT_ACTIONS[seg]}")
        seg_df = filtered[filtered["Segment"] == seg]
        st.caption(
            f"{len(seg_df):,} customers · avg recency {seg_df['Recency'].mean():.0f} days · "
            f"avg frequency {seg_df['Frequency'].mean():.1f} orders · "
            f"avg spend £{seg_df['Monetary'].mean():,.0f}"
        )

# ---------------- Data table ----------------
st.divider()
st.subheader("Customer-Level Data")
st.dataframe(
    filtered.sort_values("Monetary", ascending=False).reset_index(drop=True),
    use_container_width=True,
)
