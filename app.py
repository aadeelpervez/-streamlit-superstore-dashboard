import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Superstore Dashboard", layout="wide")
st.title("📊 Superstore Sales Dashboard")

@st.cache_data
def load_data():
    df = pd.read_csv("superstore_sales.csv.csv")
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    return df

df = load_data()

# Sidebar Filters
st.sidebar.header("🔍 Filters")

region = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique())
)

category = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].dropna().unique()),
    default=sorted(df["Category"].dropna().unique())
)

filtered = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category))
]

# KPI Cards
c1, c2, c3, c4 = st.columns(4)
c1.metric("💰 Total Sales", f"${filtered['Sales'].sum():,.2f}")
c2.metric("📈 Total Profit", f"${filtered['Profit'].sum():,.2f}")
c3.metric("📦 Total Quantity", f"{int(filtered['Quantity'].sum()):,}")
c4.metric("🧾 Total Orders", f"{len(filtered):,}")

st.divider()

# Charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("Sales by Category")
    cat_sales = filtered.groupby("Category")["Sales"].sum().reset_index()
    fig1 = px.bar(cat_sales, x="Category", y="Sales", color="Category", title="Total Sales by Category")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("Profit by Region")
    reg_profit = filtered.groupby("Region")["Profit"].sum().reset_index()
    fig2 = px.bar(reg_profit, x="Region", y="Profit", color="Region", title="Total Profit by Region")
    st.plotly_chart(fig2, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    st.subheader("Sales by Segment")
    seg_sales = filtered.groupby("Segment")["Sales"].sum().reset_index()
    fig3 = px.pie(seg_sales, names="Segment", values="Sales", title="Sales Share by Segment")
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    st.subheader("Top 10 States by Sales")
    top_states = filtered.groupby("State")["Sales"].sum().nlargest(10).reset_index()
    fig4 = px.bar(top_states, x="Sales", y="State", orientation="h", title="Top 10 States by Sales")
    st.plotly_chart(fig4, use_container_width=True)

# Monthly Trend
st.subheader("📅 Monthly Sales Trend")
trend = filtered.groupby(filtered["Order Date"].dt.to_period("M"))["Sales"].sum().reset_index()
trend["Order Date"] = trend["Order Date"].astype(str)
fig5 = px.line(trend, x="Order Date", y="Sales", title="Sales Over Time")
st.plotly_chart(fig5, use_container_width=True)

# Data Table
st.subheader("📋 Filtered Data")
st.dataframe(filtered.head(100))

st.caption("Task 3 — End-to-End Data Analysis Dashboard")