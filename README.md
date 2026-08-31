# Customer Segmentation for E-Commerce Retail

RFM (Recency, Frequency, Monetary) analysis + K-Means clustering to segment ~4,300 customers
of a UK-based online retailer into actionable groups — plus an interactive Streamlit dashboard
for exploring the results.

## Why this project

Retailers can't treat every customer the same. This project answers: *which customers deserve
retention investment, which need a win-back push, and which aren't worth high-touch marketing
spend?* It's a compact end-to-end example of turning an unsupervised ML technique into a
business-ready recommendation.

## Dataset

[UCI Online Retail Dataset](https://archive.ics.uci.edu/dataset/352/online+retail) — 500K+
transactions (Dec 2010–Dec 2011) from a UK-based non-store online retailer selling gift-ware.

## Approach

1. **Clean** the transaction log (remove cancellations, missing/placeholder customer IDs, non-positive quantities/prices)
2. **Engineer RFM features** per customer, log-transform skewed features, standardize
3. **Choose k** via Elbow Method + Silhouette Score
4. **Cluster** with K-Means (k=4) and map clusters to human-readable segments:
   `Champions`, `Loyal Customers`, `At Risk`, `Lost / Low-Value`
5. **Translate** each segment into a concrete marketing action
6. **Visualize** results in a Streamlit dashboard for non-technical stakeholders

## Project structure

```
customer_segmentation/
├── data/
│   └── online_retail.csv          # raw transaction data
├── notebooks/
│   └── customer_segmentation.ipynb # full analysis, executed with outputs
├── outputs/
│   └── customer_segments.csv       # per-customer segment labels (feeds the dashboard)
├── app/
│   └── dashboard.py                # Streamlit dashboard
└── requirements.txt
```

## Running it

```bash
pip install -r requirements.txt

# Explore the analysis
jupyter notebook notebooks/customer_segmentation.ipynb

# Launch the dashboard
cd app
streamlit run dashboard.py
```

## Key result

A small share of customers ("Champions") generates a disproportionate share of revenue —
a classic Pareto pattern. Segmenting on RFM instead of treating all customers uniformly lets
marketing spend be allocated by expected return: retention budget toward Champions/Loyal,
win-back budget toward At Risk, minimal spend on Lost customers.

## Tech stack

Python · pandas · scikit-learn (KMeans) · matplotlib / seaborn · Streamlit · Plotly
