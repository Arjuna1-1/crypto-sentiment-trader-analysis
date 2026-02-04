# One-Page Write-up — Trader Sentiment Analysis

## Methodology
I combined two datasets: the Bitcoin Fear & Greed Index (daily sentiment) and Hyperliquid trade-level historical data. First, timestamps were parsed and normalized (epoch ms → UTC → Asia/Kolkata) and both datasets were aligned to a single daily key (`trade_date` / `fg_date`). Trade-level data were aggregated into market-level daily metrics and trader-day metrics. Core features computed per trader/day included: daily PnL, win flag, trade count, average & median trade size, trade size standard deviation, cumulative PnL, running peak and drawdown (proxy), and simple leverage if present. From these we derived trader-level summaries (avg trades/day, avg_daily_pnl, pnl volatility, profitable_day_ratio, max_drawdown) used for segmentation and clustering. Statistical comparisons (Welch’s t-tests) and descriptive tables/plots were used to evaluate behavior and performance across sentiment regimes. Additional bonus work included a simple logistic model to predict next-day profitability (proof-of-concept) and KMeans clustering to extract behavioral archetypes.

## Key Findings & Evidence
> **Important data limitation:** After alignment, trading activity in this dataset overlaps *only* with Greed sentiment days; Fear days contain no trading observations. All conclusions therefore describe behavior **within** Greed regimes and explicitly acknowledge the lack of Fear-regime trade data.

1. **Regime concentration (table & plot):**  
   - Count of trading days by sentiment shows activity concentrated in Greed; Fear days exist in the sentiment index but have no matching trades.  
   - Evidence: `market_sentiment_df` counts and bar chart.

2. **Heightened activity & position sizing during Greed (tables + charts):**  
   - During Greed days the market-level averages show **higher trades/day** and **larger average trade sizes**. Traders take more and larger positions when sentiment is optimistic.  
   - Evidence: `trade_freq_summary`, `position_size_summary`, bar plots.

3. **Directional bias & risk profile (tables + charts):**  
   - Long/short analysis indicates a **strong long bias** during Greed regimes.  
   - Risk measures show **higher PnL volatility** and meaningful drawdowns even as average PnL increases, indicating a risk-on environment with substantial downside exposure.  
   - Evidence: long/short counts, `daily_market_metrics` volatility, drawdown summaries.

4. **Heterogeneous trader archetypes (clustering summary):**  
   - Clustering revealed three archetypes: (a) Overactive Risk Takers — high frequency, high volatility, negative drawdowns; (b) Consistent Performers — high activity but controlled drawdowns and high profitable-day ratio; (c) High-Impact Power Traders — small group with very large PnL and extreme volatility.  
   - Evidence: `cluster_summary` and per-cluster metric tables.

5. **Predictive signal (proof-of-concept):**  
   - A logistic regression using sentiment + behavioral features can produce preliminary predictive signal for next-day profitability, but evaluation is limited by very small overlapping samples—results are illustrative, not production-ready.

## Strategy Recommendations (actionable)
- **Rule 1 — Risk-Controlled Participation in Greed Regimes:**  
  Allow elevated participation when sentiment is Greed (higher trade frequency), but **apply strict sizing/leverage caps** to control drawdown. Operationalize by: (a) limiting position size to a fixed fraction of the trader’s historical average (e.g., ≤ X% of avg position), or preferably (b) dynamically capping leverage/size based on recent realized volatility (reduce target size when short-term volatility > threshold). Rationale: captures upside of optimistic markets while containing tail losses demonstrated by observed drawdowns.

- **Rule 2 — Selective Long Exposure, Avoid Indiscriminate Overtrading:**  
  Exploit the Greed regime long bias through **fewer, higher-conviction long trades** rather than increasing trade count indiscriminately. For frequent or inconsistent traders, implement filters (e.g., require multi-timeframe confirmation or minimum expected return signal) before opening positions. Rationale: reduces noise-driven losses and aligns exposure to the dominant directional trend.

## Limitations & Next Steps
- **Major limitation:** No trades occurred on Fear days in the provided sample, so cross-regime causal claims are not possible here. Conclusions are conditional on the dataset’s Greed-biased activity.  
- **Data extensions:** Acquire a broader timespan or additional trading sources to capture Fear regimes.  
- **Modeling extensions:** With more data, expand the predictive model (time-series features, class balancing) and validate strategy rules via backtest (transaction costs, slippage).  
- **Practical:** Implement the suggested rules as risk policies (position size & leverage caps) and monitor live performance metrics; use dashboard outputs to track regime concentration and cluster membership over time.

---