
import streamlit as st
import pandas as pd
import plotly.express as px

# Load your dataset
df = pd.read_csv(r"C:\Coding\PythonProjects\E_commerce_project\clean_sales.csv")

# Sidebar Filters
st.sidebar.header("🔎 Filters")
year = st.sidebar.multiselect("Select Year", df['year'].unique(), default=df['year'].unique())
month = st.sidebar.multiselect("Select Month", df['month'].unique(), default=df['month'].unique())
category = st.sidebar.multiselect("Select Category", df['category'].unique(), default=df['category'].unique())

# Apply Filters
filtered_df = df[
    (df['year'].isin(year)) &
    (df['month'].isin(month)) &
    (df['category'].isin(category))
]

# KPI Calculations
total_sales = filtered_df['amount'].sum()
total_profit = filtered_df['profit'].sum()
total_quantity = filtered_df['qty'].sum()

# --- CUSTOM CSS for Stylish KPIs ---
st.markdown("""
    <style>
    .kpi-card {
        background-color: #f5f7fa;
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 2px 2px 8px rgba(0,0,0,0.1);
        margin: 10px;
    }
    .kpi-value {
        font-size: 28px;
        font-weight: bold;
        color: #2E86C1;
    }
    .kpi-label {
        font-size: 16px;
        color: #555;
    }
    </style>
""", unsafe_allow_html=True)

# Dashboard Title
st.title("📊 E-Commerce Sales Dashboard")
st.markdown("---")

# KPIs in styled cards
kpi1, kpi2, kpi3 = st.columns(3)

with kpi1:
    st.markdown(f"<div class='kpi-card'><div class='kpi-value'>₹{total_sales:,.0f}</div><div class='kpi-label'>Total Sales</div></div>", unsafe_allow_html=True)

with kpi2:
    st.markdown(f"<div class='kpi-card'><div class='kpi-value'>₹{total_profit:,.0f}</div><div class='kpi-label'>Total Profit</div></div>", unsafe_allow_html=True)

with kpi3:
    st.markdown(f"<div class='kpi-card'><div class='kpi-value'>{total_quantity:,}</div><div class='kpi-label'>Quantity Sold</div></div>", unsafe_allow_html=True)

st.markdown("---")

# 2×2 Grid for Charts
row1_col1, row1_col2 = st.columns(2)
row2_col1, row2_col2 = st.columns(2)

# Chart 1: Sales by Category
with row1_col1:
    st.subheader("📦 Sales by Category")
    fig1 = px.bar(filtered_df.groupby("category", as_index=False)["amount"].sum(),
                  x="category", y="amount", text="amount", color="category",
                  color_discrete_sequence=px.colors.qualitative.Safe)
    fig1.update_traces(texttemplate='%{text:.2s}', textposition='outside')
    fig1.update_layout(template="plotly_white")
    st.plotly_chart(fig1, use_container_width=True)

# Chart 2: Sales by Month
with row1_col2:
    st.subheader("📅 Sales by Month")
    fig2 = px.line(filtered_df.groupby("month", as_index=False)["amount"].sum(),
                   x="month", y="amount", markers=True,
                   color_discrete_sequence=["#2E86C1"])
    fig2.update_layout(template="plotly_white")
    st.plotly_chart(fig2, use_container_width=True)

# Chart 3: Profit by Category
with row2_col1:
    st.subheader("💰 Profit by Category")
    fig3 = px.bar(filtered_df.groupby("category", as_index=False)["profit"].sum(),
                  x="category", y="profit", text="profit", color="category",
                  color_discrete_sequence=px.colors.qualitative.Pastel)
    fig3.update_traces(texttemplate='%{text:.2s}', textposition='outside')
    fig3.update_layout(template="plotly_white")
    st.plotly_chart(fig3, use_container_width=True)

# Chart 4: Quantity by State
with row2_col2:
    st.subheader("🚚 Quantity Sold by State")
    fig4 = px.bar(filtered_df.groupby("ship-state", as_index=False)["qty"].sum(),
                  x="ship-state", y="qty", text="qty", color="ship-state",
                  color_discrete_sequence=px.colors.qualitative.Vivid)
    fig4.update_traces(texttemplate='%{text:.2s}', textposition='outside')
    fig4.update_layout(template="plotly_white", xaxis_tickangle=-45)
    st.plotly_chart(fig4, use_container_width=True)
