
import streamlit as st
import pandas as pd
import plotly.express as px

# Page settings
st.set_page_config(
    page_title="Retail Business Analytics",
    page_icon="📊",
    layout="wide"
)

# Dashboard title

st.title("📊 Retail Business Performance & Profitability Analysis")

st.markdown(
    "Analyze sales, profit, customer behavior and product performance "
    "using interactive business intelligence."
)

st.divider()


# --------------------------------
# LOAD DATASET
# --------------------------------

try:
    df = pd.read_csv(
        "01_Dataset/Cleaned_Superstore.csv"
    )

    df["Order Date"] = pd.to_datetime(df["Order Date"])

    st.success("Dataset loaded successfully!")

except FileNotFoundError:
    st.error("Cleaned dataset not found. Please check the file location.")
    st.stop()

# Display dataset information
st.subheader("Dataset Overview")

st.write("Total Records:", len(df))
st.write("Total Columns:", len(df.columns))

st.dataframe(df.head())

# --------------------------------
# INTERACTIVE SIDEBAR FILTERS
# --------------------------------

st.sidebar.header("Dashboard Filters")

# Region filter
region_options = ["All"] + sorted(df["Region"].unique().tolist())

selected_region = st.sidebar.selectbox(
    "Select Region",
    region_options
)

# Category filter
category_options = ["All"] + sorted(df["Category"].unique().tolist())

selected_category = st.sidebar.selectbox(
    "Select Category",
    category_options
)

# Customer segment filter
segment_options = ["All"] + sorted(df["Segment"].unique().tolist())

selected_segment = st.sidebar.selectbox(
    "Select Customer Segment",
    segment_options
)

# Apply selected filters
if selected_region != "All":
    df = df[df["Region"] == selected_region]

if selected_category != "All":
    df = df[df["Category"] == selected_category]

if selected_segment != "All":
    df = df[df["Segment"] == selected_segment]

# Date range filter
st.sidebar.subheader("Select Date Range")

start_date = st.sidebar.date_input(
    "Start Date",
    value=df["Order Date"].min().date()
)

end_date = st.sidebar.date_input(
    "End Date",
    value=df["Order Date"].max().date()
)

# Apply date filter
df = df[
    (df["Order Date"].dt.date >= start_date) &
    (df["Order Date"].dt.date <= end_date)
]

# --------------------------------
# KEY PERFORMANCE INDICATORS
# --------------------------------

st.subheader("Business Performance Overview")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
profit_margin = (total_profit / total_sales) * 100

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Total Customers", f"{total_customers:,}")
col5.metric("Profit Margin", f"{profit_margin:.2f}%")

# --------------------------------
# SALES BY CATEGORY
# --------------------------------

st.subheader("Sales Analysis by Category")

category_sales = df.groupby("Category")["Sales"].sum().reset_index()

fig = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    title="Total Sales by Category",
    color="Category",
    text_auto=".2s"
)

fig.update_layout(
    xaxis_title="Product Category",
    yaxis_title="Total Sales"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# PROFIT BY REGION
# --------------------------------

st.subheader("Profit Analysis by Region")

region_profit = df.groupby("Region")["Profit"].sum().reset_index()

fig = px.bar(
    region_profit,
    x="Region",
    y="Profit",
    title="Total Profit by Region",
    color="Region",
    text_auto=".2s"
)

fig.update_layout(
    xaxis_title="Region",
    yaxis_title="Total Profit"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# MONTHLY SALES TREND
# --------------------------------

st.subheader("Monthly Sales Trend")

df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales"].sum().reset_index()

fig = px.line(
    monthly_sales,
    x="Month",
    y="Sales",
    title="Monthly Sales Trend",
    markers=True
)

fig.update_layout(
    xaxis_title="Month",
    yaxis_title="Total Sales"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# CUSTOMER SEGMENT ANALYSIS
# --------------------------------

st.subheader("Customer Segment Analysis")

segment_sales = df.groupby("Segment").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).reset_index()

fig = px.bar(
    segment_sales,
    x="Segment",
    y="Total_Sales",
    title="Sales by Customer Segment",
    color="Segment",
    text_auto=".2s"
)

fig.update_layout(
    xaxis_title="Customer Segment",
    yaxis_title="Total Sales"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# PROFIT BY SUB-CATEGORY
# --------------------------------

st.subheader("Product Profitability Analysis")

subcategory_profit = df.groupby("Sub-Category")["Profit"].sum().reset_index()

subcategory_profit = subcategory_profit.sort_values(
    by="Profit",
    ascending=False
)

fig = px.bar(
    subcategory_profit,
    x="Profit",
    y="Sub-Category",
    orientation="h",
    title="Profit by Product Sub-Category",
    color="Profit",
    text_auto=".2s"
)

fig.update_layout(
    xaxis_title="Total Profit",
    yaxis_title="Sub-Category",
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# DISCOUNT IMPACT ANALYSIS
# --------------------------------

st.subheader("Discount Impact Analysis")

discount_analysis = df.groupby("Discount").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).reset_index()

fig = px.bar(
    discount_analysis,
    x="Discount",
    y="Total_Profit",
    title="Profit by Discount Level",
    color="Total_Profit",
    text_auto=".2s"
)

fig.update_layout(
    xaxis_title="Discount Level",
    yaxis_title="Total Profit",
    xaxis=dict(tickformat=".0%")
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# SHIPPING MODE ANALYSIS
# --------------------------------

st.subheader("Shipping Mode Analysis")

shipping_analysis = df.groupby("Ship Mode").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).reset_index()

fig = px.bar(
    shipping_analysis,
    x="Ship Mode",
    y="Total_Sales",
    title="Sales by Shipping Mode",
    color="Ship Mode",
    text_auto=".2s"
)

fig.update_layout(
    xaxis_title="Shipping Mode",
    yaxis_title="Total Sales"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# TOP 10 PRODUCTS BY SALES
# --------------------------------

st.subheader("Top 10 Products by Sales")

top_products = df.groupby("Product Name")["Sales"].sum().reset_index()

top_products = top_products.sort_values(
    by="Sales",
    ascending=False
).head(10)

fig = px.bar(
    top_products,
    x="Sales",
    y="Product Name",
    orientation="h",
    title="Top 10 Best-Selling Products",
    color="Sales",
    text_auto=".2s"
)

fig.update_layout(
    xaxis_title="Total Sales",
    yaxis_title="Product Name",
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# DOWNLOAD FILTERED DATA
# --------------------------------

st.subheader("Download Analysis Data")

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Data as CSV",
    data=csv_data,
    file_name="Retail_Sales_Analysis.csv",
    mime="text/csv"
)
