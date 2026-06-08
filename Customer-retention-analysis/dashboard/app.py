import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.title("Customer Retention & Churn Analysis Dashboard")

# Load data
BASE_DIR = Path(__file__).resolve().parent.parent
df = pd.read_csv(BASE_DIR / "outputs" / "cleaned_data.csv")

# KPIs
total_customers = len(df)
churn_rate = (df["Churn"] == "Yes").mean() * 100
avg_tenure = df["tenure"].mean()
monthly_revenue = df["MonthlyCharges"].sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Customers", total_customers)
col2.metric("Churn Rate", f"{churn_rate:.2f}%")
col3.metric("Avg Tenure", f"{avg_tenure:.1f}")
col4.metric("Revenue", f"${monthly_revenue:,.0f}")

# Sidebar filter
contract = st.sidebar.selectbox(
    "Contract Type",
    ["All"] + list(df["Contract"].unique())
)

if contract != "All":
    df = df[df["Contract"] == contract]

# Chart
fig = px.histogram(
    df,
    x="Contract",
    color="Churn",
    barmode="group",
    title="Contract Type vs Churn"
)

st.plotly_chart(fig)

# Insights
st.subheader("Key Insights")

st.write("""
- Month-to-month customers show the highest churn.
- Customers with short tenure are more likely to leave.
- Electronic check users churn more frequently.
- Two-year contracts have the strongest retention.
""")