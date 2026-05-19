import streamlit as st
import pandas as pd
import plotly.express as px

# Page Config
st.set_page_config(
    page_title="Sales Dashboard",
    layout="wide"
)

# Dashboard Title
st.title("📊 Sales & Revenue Analysis Dashboard")

# Load Dataset
df = pd.read_csv("sales_data.csv")

# Convert Date Column
df['Date'] = pd.to_datetime(df['Date'])

# =========================
# SIDEBAR FILTERS
# =========================

st.sidebar.header("Dashboard Filters")

# Date Filter
start_date = st.sidebar.date_input(
    "Start Date",
    df['Date'].min()
)

end_date = st.sidebar.date_input(
    "End Date",
    df['Date'].max()
)

# Category Filter
category = st.sidebar.multiselect(
    "Select Category",
    options=df['Category'].unique(),
    default=df['Category'].unique()
)

# Region Filter
region = st.sidebar.multiselect(
    "Select Region",
    options=df['Region'].unique(),
    default=df['Region'].unique()
)

# Apply Filters
filtered_df = df[
    (df['Date'] >= pd.to_datetime(start_date)) &
    (df['Date'] <= pd.to_datetime(end_date)) &
    (df['Category'].isin(category)) &
    (df['Region'].isin(region))
]

# =========================
# KPI SECTION
# =========================

total_sales = filtered_df['Sales'].sum()
total_profit = filtered_df['Profit'].sum()
total_orders = filtered_df['Order ID'].nunique()
average_sales = filtered_df['Sales'].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", total_orders)
col4.metric("Average Sales", f"${average_sales:,.2f}")

st.markdown("---")

# =========================
# SALES TREND CHART
# =========================

sales_trend = filtered_df.groupby('Date')['Sales'].sum().reset_index()

fig1 = px.line(
    sales_trend,
    x='Date',
    y='Sales',
    title='Sales Trend Over Time',
    markers=True
)

st.plotly_chart(fig1, use_container_width=True)

# =========================
# TOP PRODUCTS
# =========================

top_products = (
    filtered_df.groupby('Product')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(5)
    .reset_index()
)

fig2 = px.bar(
    top_products,
    x='Product',
    y='Sales',
    title='Top Performing Products'
)

st.plotly_chart(fig2, use_container_width=True)

# =========================
# CATEGORY SALES
# =========================

category_sales = (
    filtered_df.groupby('Category')['Sales']
    .sum()
    .reset_index()
)

fig3 = px.pie(
    category_sales,
    names='Category',
    values='Sales',
    title='Revenue by Category'
)

st.plotly_chart(fig3, use_container_width=True)

# =========================
# REGIONAL SALES
# =========================

region_sales = (
    filtered_df.groupby('Region')['Sales']
    .sum()
    .reset_index()
)

fig4 = px.bar(
    region_sales,
    x='Region',
    y='Sales',
    title='Regional Sales Analysis'
)

st.plotly_chart(fig4, use_container_width=True)

# =========================
# PROFIT VS SALES
# =========================

fig5 = px.scatter(
    filtered_df,
    x='Sales',
    y='Profit',
    color='Category',
    size='Quantity',
    hover_data=['Product'],
    title='Profit vs Sales'
)

st.plotly_chart(fig5, use_container_width=True)

# =========================
# DATA TABLE
# =========================

st.subheader("Filtered Dataset")

st.dataframe(filtered_df)