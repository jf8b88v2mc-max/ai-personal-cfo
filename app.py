from src.pdf_loader import parse_pdf_transactions
import streamlit as st

from src.insights import generate_insights
from src.chat import answer_financial_question
from src.ai_chat import answer_with_ai

import plotly.express as px
from src.budget import (
    load_budget,
    budget_vs_actual,
)
from src.load_data import load_transactions
from src.clean_data import clean_transactions
from src.categorise import categorise_transactions
from src.analysis import (
    calculate_summary,
    category_summary,
    monthly_cashflow_summary,
    filter_by_month,
    filter_by_category,
    largest_transactions,
    top_transactions,
)

st.set_page_config(
    page_title="AI Personal CFO",
    page_icon="💰",
    layout="wide",
)

st.title("💰 AI Personal CFO")

uploaded_file = st.file_uploader(
    "Upload your bank transactions",
    type=["csv", "pdf"],
)

if uploaded_file is not None:
    file_extension = uploaded_file.name.lower().split(".")[-1]

    try:
        if file_extension == "csv":
            df = load_transactions(uploaded_file)

        elif file_extension == "pdf":
            df = parse_pdf_transactions(uploaded_file)

        else:
            st.error("Unsupported file type.")
            st.stop()

    except Exception as error:
        st.error(f"Unable to load the statement: {error}")
        st.stop()

else:
    df = load_transactions(
        "data/raw/sample_transactions.csv"
    )

df = clean_transactions(df)
df = categorise_transactions(df)

st.header("Financial Summary")

# Load data
if uploaded_file is not None:

    file_extension = uploaded_file.name.lower().split(".")[-1]

    try:
        if file_extension == "csv":
            df = load_transactions(uploaded_file)

        elif file_extension == "pdf":
            df = parse_pdf_transactions(uploaded_file)

        else:
            st.error("Unsupported file type.")
            st.stop()

    except Exception as error:
        st.error(f"Unable to load the statement: {error}")
        st.stop()
else:
    df = load_transactions(
        "data/raw/sample_transactions.csv"
    )
df = clean_transactions(df)
df = categorise_transactions(df)
budget_df = load_budget(
    "data/raw/monthly_budget.csv"
)
budget_comparison = budget_vs_actual(
    budget_df,
    df,
)
largest_expenses = largest_transactions(df)

display_budget = budget_comparison.copy()

display_budget["Variance %"] = (
    display_budget["Variance %"]
    .map("{:.1%}".format)
)

months = sorted(df["Month"].unique())

selected_month = st.sidebar.selectbox(
    "Select Month",
    ["All"] + months,
)

df = filter_by_month(
    df,
    selected_month,
)
categories = sorted(df["Category"].unique())

selected_category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + categories,
)

df = filter_by_category(
    df,
    selected_category,
)
summary = calculate_summary(df)

financial_insights = generate_insights(
    summary,
    budget_comparison,
    largest_expenses,
)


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
left, right = st.columns(2)

with left:
    st.subheader("Expenses by Category")

    category_df = category_summary(df)

    fig = px.bar(
        category_df,
        x="Category",
        y="Expenses",
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

with right:
    st.subheader("Top 10 Expenses")

    top_df = top_transactions(df)

    st.dataframe(
        top_df,
        hide_index=True,
        use_container_width=True,
    )

    st.divider()

st.subheader("Filtered Transactions")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True,
)

st.divider()

st.subheader("Budget vs Actual")

st.dataframe(
    display_budget,
    use_container_width=True,
    hide_index=True,
    column_config={
        "Budget": st.column_config.NumberColumn(
            "Budget",
            format="$%.2f",
        ),
        "Actual": st.column_config.NumberColumn(
            "Actual",
            format="$%.2f",
        ),
        "Variance": st.column_config.NumberColumn(
            "Variance",
            format="$%.2f",
        ),
        
    },
)
st.subheader("Financial Insights")

with st.container(border=True):

    st.markdown("### 📊 Executive Summary")

    for insight in financial_insights:
        st.markdown(f"- {insight}")

st.divider()

st.divider()

st.subheader("Ask Your AI Personal CFO")

question = st.text_input(
    "Ask a question about your finances",
    placeholder="For example: Where could I reduce spending?",
)

if question:
    with st.spinner("Analysing your finances..."):
        answer = answer_with_ai(
            question,
            summary,
            budget_comparison,
            largest_expenses,
        )

    st.info(answer)