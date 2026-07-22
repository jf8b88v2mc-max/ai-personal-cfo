import streamlit as st

import plotly.express as px

from src.load_data import load_transactions
from src.clean_data import clean_transactions
from src.categorise import categorise_transactions
from src.analysis import (
    calculate_summary,
    category_summary,
)

st.set_page_config(
    page_title="AI Personal CFO",
    page_icon="💰",
    layout="wide",
)

st.title("💰 AI Personal CFO")

uploaded_file = st.file_uploader(
    "Upload your bank transactions",
    type="csv"
)

st.header("Financial Summary")

# Load data
if uploaded_file is not None:
    df = load_transactions(uploaded_file)
else:
    df = load_transactions(
        "data/raw/sample_transactions.csv"
    )
df = clean_transactions(df)
df = categorise_transactions(df)

summary = calculate_summary(df)

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Income",
    f"${summary['total_income']:,.2f}"
)

col2.metric(
    "Expenses",
    f"${summary['total_expenses']:,.2f}"
)

col3.metric(
    "Net Cash Flow",
    f"${summary['net_cash_flow']:,.2f}"
)

col4.metric(
    "Savings Rate",
    f"{summary['savings_rate']:.1%}"
)

st.divider()

st.subheader("Transactions")

st.dataframe(df, use_container_width=True)

st.divider()

st.subheader("Expenses by Category")

category_df = category_summary(df)

fig = px.bar(
    category_df,
    x="Category",
    y="Expenses",
    title="Spending by Category"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.dataframe(
    category_df,
    use_container_width=True

)