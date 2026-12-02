# E-Commerce & Customer Behavior Analytics

End-to-end data analytics pipeline and interactive Streamlit dashboard built using **Python, Pandas, Plotly, and Streamlit** to analyze transactional behavior and segment customers via **RFM (Recency, Frequency, Monetary)** scoring.

## Key Results (Online Retail Dataset - 540K+ Rows)
- **Total Revenue:** ,887,208.89 across **18,532 orders**
- **Active Customers:** 4,338 | **Average Order Value (AOV):** .56
- **Customer Segments:** 1,139 Champions, 821 Loyal Customers, 643 At-Risk, 351 Needs Attention, 319 New/Promising, and 1,065 Hibernating/Lost
- **Top Markets:** United Kingdom (82%), Netherlands (3.21%), EIRE (2.98%), Germany (2.57%), France (2.35%)

## How to Run Locally
1. Install dependencies: pip install -r requirements.txt
2. Place dataset at data/raw/ecommerce_data.csv and run: python src/rfm_pipeline.py
3. Launch dashboard: streamlit run src/dashboard.py
