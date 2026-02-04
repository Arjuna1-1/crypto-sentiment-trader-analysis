import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ======================================================
# PAGE CONFIG
# ======================================================
st.set_page_config(
    page_title="Trader Behavior & Sentiment Dashboard",
    layout="wide"
)

st.title("📊 Trader Behavior & Market Sentiment Dashboard")

st.markdown(
    """
    This dashboard explores trader behavior, performance, and risk characteristics
    derived from historical trading data and the Bitcoin Fear & Greed Index.

    **Note:** Trading activity in this dataset overlaps predominantly with *Greed*
    sentiment regimes. Fear sentiment days contain no overlapping trades.
    """
)

# ======================================================
# LOAD PRECOMPUTED OUTPUTS
# ======================================================
daily_market_metrics = pd.read_csv("outputs/daily_market_metrics.csv")
cluster_df = pd.read_csv("outputs/cluster_df.csv")
cluster_summary = pd.read_csv("outputs/cluster_summary.csv")
market_sentiment_df = pd.read_csv("outputs/market_sentiment_df.csv")

# ======================================================
# SECTION 1 — DATA OVERVIEW
# ======================================================
st.header("1️⃣ Data Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Traders", cluster_df["Account"].nunique())
col2.metric("Total Trading Days", daily_market_metrics["trade_date"].nunique())
col3.metric("Trader Archetypes", cluster_summary.shape[0])

# ======================================================
# SECTION 2 — SENTIMENT REGIME CONCENTRATION
# ======================================================
st.header("2️⃣ Sentiment Regime Concentration")

sentiment_counts = (
    market_sentiment_df
    .groupby("sentiment_group")["trade_date"]
    .nunique()
    .reset_index(name="Trading Days")
)

st.dataframe(sentiment_counts, use_container_width=True)

fig, ax = plt.subplots()
ax.bar(sentiment_counts["sentiment_group"], sentiment_counts["Trading Days"])
ax.set_title("Trading Days by Sentiment Regime")
ax.set_xlabel("Sentiment")
ax.set_ylabel("Number of Trading Days")
st.pyplot(fig)

# ======================================================
# SECTION 3 — MARKET-LEVEL PERFORMANCE
# ======================================================
st.header("3️⃣ Market-Level Performance (Greed Regime)")

st.dataframe(
    market_sentiment_df[
        ["trade_date", "total_pnl", "win_rate", "trades_per_day"]
    ],
    use_container_width=True
)

fig, ax = plt.subplots()
ax.plot(
    market_sentiment_df["trade_date"],
    market_sentiment_df["total_pnl"]
)
ax.set_title("Daily Total PnL (Greed Regime)")
ax.set_xlabel("Date")
ax.set_ylabel("Total PnL")
st.pyplot(fig)

# ======================================================
# SECTION 4 — TRADER BEHAVIOR DISTRIBUTIONS
# ======================================================
st.header("4️⃣ Trader Behavior Distributions")

metric_choice = st.selectbox(
    "Select a trader metric to explore:",
    [
        "avg_trades_per_day",
        "avg_daily_pnl",
        "pnl_volatility",
        "profitable_day_ratio",
        "max_drawdown"
    ]
)

fig, ax = plt.subplots()
ax.hist(cluster_df[metric_choice].dropna(), bins=20)
ax.set_title(f"Distribution of {metric_choice}")
ax.set_xlabel(metric_choice)
ax.set_ylabel("Number of Traders")
st.pyplot(fig)

# ======================================================
# SECTION 5 — TRADER ARCHETYPES
# ======================================================
st.header("5️⃣ Trader Archetypes")

st.dataframe(cluster_summary, use_container_width=True)

selected_cluster = st.selectbox(
    "Select a trader archetype (cluster):",
    sorted(cluster_df["cluster"].unique())
)

cluster_view = cluster_df[cluster_df["cluster"] == selected_cluster]

st.subheader(f"Cluster {selected_cluster} — Trader Details")
st.dataframe(cluster_view, use_container_width=True)

# ======================================================
# SECTION 6 — KEY TAKEAWAYS
# ======================================================
st.header("6️⃣ Key Takeaways")

st.markdown(
    """
    - Trading activity is concentrated in **Greed sentiment regimes**, with no
      observed overlap during Fear periods.
    - Greed regimes are associated with **higher activity, larger trade sizes,
      and increased volatility**.
    - Traders naturally segment into **distinct behavioral archetypes**, including
      overactive risk-takers, consistent performers, and high-impact traders.
    """
)
