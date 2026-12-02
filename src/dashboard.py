import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="E-Commerce Behavior Analytics", layout="wide")
st.title("🛒 E-Commerce & Customer Behavior Analytics")

tx_path = Path("data/processed/cleaned_transactions.csv")
rfm_path = Path("data/processed/customer_rfm_segments.csv")

if not tx_path.exists() or not rfm_path.exists():
    st.error("Processed files nahi mili! Pehle `python src/rfm_pipeline.py` run karein.")
    st.stop()

df = pd.read_csv(tx_path, parse_dates=["InvoiceDate"])
rfm = pd.read_csv(rfm_path)

total_revenue = df["TotalSpend"].sum()
total_orders = df["InvoiceNo"].nunique()
total_customers = rfm["CustomerID"].nunique()
aov = total_revenue / total_orders if total_orders > 0 else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"${total_revenue:,.2f}")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Active Customers", f"{total_customers:,}")
col4.metric("Avg Order Value (AOV)", f"${aov:,.2f}")

st.divider()

c1, c2 = st.columns(2)

with c1:
    st.subheader("Customer Segments (RFM)")
    seg_counts = rfm["Segment"].value_counts().reset_index()
    seg_counts.columns = ["Segment", "Customers"]
    fig_seg = px.bar(seg_counts, x="Segment", y="Customers", color="Segment", text_auto=True)
    st.plotly_chart(fig_seg, use_container_width=True)

with c2:
    st.subheader("Revenue by Country")
    country_rev = df.groupby("Country")["TotalSpend"].sum().reset_index().sort_values("TotalSpend", ascending=False)
    fig_country = px.pie(country_rev, names="Country", values="TotalSpend", hole=0.4)
    st.plotly_chart(fig_country, use_container_width=True)

st.subheader("Explore Customer Segments")
selected_seg = st.selectbox("Select Segment", ["All"] + sorted(rfm["Segment"].unique().tolist()))
filtered_rfm = rfm if selected_seg == "All" else rfm[rfm["Segment"] == selected_seg]
st.dataframe(filtered_rfm, use_container_width=True)