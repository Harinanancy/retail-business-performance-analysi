
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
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

# ==========================================
# AI-BASED PROFIT PREDICTION
# ==========================================

import joblib
from pathlib import Path

st.header("🤖 AI-Based Profit Prediction")

st.write(
    "Enter order details to estimate the expected retail profit."
)

# Load saved Machine Learning model
project_folder = Path(__file__).resolve().parent

model_path = (
    project_folder
    / "05_Machine_Learning"
    / "profit_model.pkl"
)

model = joblib.load(model_path)

# User inputs
col1, col2 = st.columns(2)

with col1:
    sales = st.number_input(
        "Sales ($)", min_value=0.01, value=100.0
    )

    quantity = st.number_input(
        "Quantity", min_value=1, value=2
    )

    discount = st.selectbox(
        "Discount",
        [0.00, 0.10, 0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80]
    )

    category = st.selectbox(
        "Category",
        ["Furniture", "Office Supplies", "Technology"]
    )

    sub_category = st.selectbox(
        "Sub-Category",
        [
            "Accessories", "Appliances", "Art",
            "Binders", "Bookcases", "Chairs",
            "Copiers", "Envelopes", "Fasteners",
            "Furnishings", "Labels", "Machines",
            "Paper", "Phones", "Storage",
            "Supplies", "Tables"
        ]
    )

with col2:
    region = st.selectbox(
        "Region",
        ["Central", "East", "South", "West"]
    )

    segment = st.selectbox(
        "Customer Segment",
        ["Consumer", "Corporate", "Home Office"]
    )

    ship_mode = st.selectbox(
        "Ship Mode",
        [
            "Standard Class",
            "Second Class",
            "First Class",
            "Same Day"
        ]
    )

    state = st.selectbox(
        "State",
        sorted(df["State"].dropna().unique())
    )

    order_month = st.selectbox(
        "Order Month",
        list(range(1, 13))
    )

    order_year = st.selectbox(
        "Order Year",
        [2014, 2015, 2016, 2017]
    )

# Prediction button
if st.button("Predict Profit"):

    input_data = pd.DataFrame([{
        "Sales": sales,
        "Quantity": quantity,
        "Discount": discount,
        "Category": category,
        "Sub-Category": sub_category,
        "Region": region,
        "Segment": segment,
        "Ship Mode": ship_mode,
        "State": state,
        "Order Month": order_month,
        "Order Year": order_year
    }])

    prediction = model.predict(input_data)[0]

    st.subheader("Predicted Profit")

    st.metric(
        "Estimated Profit",
        f"${prediction:,.2f}"
    )

    if prediction < 0:
        st.warning("This order is predicted to make a loss.")
    else:
        st.success("This order is predicted to make a profit.")

    st.caption(
        "This is an experimental ML estimate, not a guaranteed profit."
    )

# ==========================================
# MODEL PERFORMANCE ANALYSIS
# ==========================================


# ==========================================
# MODEL PERFORMANCE ANALYSIS
# ==========================================

st.header("📊 Machine Learning Model Performance")

# Load saved evaluation files
project_folder = Path(__file__).resolve().parent

metrics_path = (
    project_folder / "05_Machine_Learning" / "model_metrics.csv"
)

prediction_path = (
    project_folder / "05_Machine_Learning" / "prediction_results.csv"
)

comparison_path = (
    project_folder / "05_Machine_Learning" / "model_comparison.csv"
)

if (
    metrics_path.exists()
    and prediction_path.exists()
    and comparison_path.exists()
):

    metrics_df = pd.read_csv(metrics_path)
    results_df = pd.read_csv(prediction_path)
    comparison_models = pd.read_csv(comparison_path)

    # Get selected model name
    selected_model = str(
        metrics_df.loc[
            metrics_df["Metric"] == "Selected Model",
            "Value"
        ].iloc[0]
    )

    # Convert performance metrics into numbers
    mae = float(metrics_df.loc[
        metrics_df["Metric"] == "MAE", "Value"
    ].iloc[0])

    rmse = float(metrics_df.loc[
        metrics_df["Metric"] == "RMSE", "Value"
    ].iloc[0])

    r2 = float(metrics_df.loc[
        metrics_df["Metric"] == "R2 Score", "Value"
    ].iloc[0])

    baseline_mae = float(metrics_df.loc[
        metrics_df["Metric"] == "Baseline MAE", "Value"
    ].iloc[0])

    baseline_r2 = float(metrics_df.loc[
        metrics_df["Metric"] == "Baseline R2 Score", "Value"
    ].iloc[0])

    # Display selected model
    st.success(f"Selected Machine Learning Model: {selected_model}")

    st.write(
        "This model was selected based on its Mean Absolute Error (MAE)."
    )

    # Display performance metrics
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Mean Absolute Error",
        f"${mae:.2f}"
    )

    col2.metric(
        "Root Mean Squared Error",
        f"${rmse:.2f}"
    )

    col3.metric(
        "R² Score",
        f"{r2:.4f}"
    )

    st.divider()

    # Compare all three machine learning models
    st.subheader("Machine Learning Model Comparison")

    fig = px.bar(
        comparison_models,
        x="Model",
        y="MAE",
        color="Model",
        title="MAE Comparison of Machine Learning Models",
        text_auto=".2f"
    )

    fig.update_layout(
        xaxis_title="Machine Learning Model",
        yaxis_title="Mean Absolute Error"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Compare selected model with baseline
    st.subheader("Selected Model vs Baseline")

    baseline_comparison = pd.DataFrame({
        "Model": [selected_model, "Baseline"],
        "MAE": [mae, baseline_mae]
    })

    fig2 = px.bar(
        baseline_comparison,
        x="Model",
        y="MAE",
        color="Model",
        title="Selected Model vs Baseline MAE",
        text_auto=".2f"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Actual vs predicted profit
    st.subheader("Actual vs Predicted Profit")

    fig3 = px.scatter(
        results_df,
        x="Actual Profit",
        y="Predicted Profit",
        title="Actual Profit vs Predicted Profit",
        opacity=0.6
    )

    minimum = min(
        results_df["Actual Profit"].min(),
        results_df["Predicted Profit"].min()
    )

    maximum = max(
        results_df["Actual Profit"].max(),
        results_df["Predicted Profit"].max()
    )

    fig3.add_shape(
        type="line",
        x0=minimum,
        y0=minimum,
        x1=maximum,
        y1=maximum,
        line=dict(dash="dash")
    )

    st.plotly_chart(fig3, use_container_width=True)

    # Model interpretation
    st.subheader("Model Evaluation Summary")

    st.write(f"Selected Model: **{selected_model}**")

    if mae < baseline_mae:
        st.success(
            "The selected model has lower prediction error "
            "than the baseline model."
        )
    else:
        st.warning(
            "The selected model has higher prediction error "
            "than the baseline model."
        )

    if r2 > baseline_r2:
        st.success(
            "The selected model has a better R² score "
            "than the baseline model."
        )
    else:
        st.warning(
            "The selected model has not improved the R² score "
            "over the baseline model."
        )

    st.caption(
        "Model predictions are experimental estimates and "
        "are not guaranteed business outcomes."
    )

else:
    st.warning(
        "Model evaluation files not found. "
        "Please run profit_prediction.py first."
    )

# FEATURE IMPORTANCE ANALYSIS

st.header("🎯 Feature Importance Analysis")

feature_path = (
    project_folder
    / "05_Machine_Learning"
    / "feature_importance.csv"
)

if feature_path.exists():

    importance_df = pd.read_csv(feature_path)

    st.write(
        "The chart shows which features influence "
        "the Extra Trees model's profit predictions most."
    )

    top_features = importance_df.head(15).copy()

    top_features["Feature"] = (
        top_features["Feature"]
        .str.replace("num__", "", regex=False)
        .str.replace("cat__", "", regex=False)
        .str.replace("_", " ", regex=False)
    )

    top_features["Importance (%)"] = (
        top_features["Importance"] * 100
    )

    fig = px.bar(
        top_features.sort_values(
            "Importance (%)",
            ascending=True
        ),
        x="Importance (%)",
        y="Feature",
        orientation="h",
        title="Top 15 Features Influencing Profit Predictions",
        color="Importance (%)",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Feature importance represents model influence, "
        "not causation."
    )

else:
    st.warning("Feature importance file not found.")

# =====================================================
# BUSINESS INSIGHTS AND RECOMMENDATIONS
# =====================================================

st.header("💡 Business Insights & Recommendations")

st.write(
    "Key business observations based on the retail "
    "profit analysis and machine learning results."
)

# 1. Sales Insight
st.subheader("1. Sales Performance")

st.info(
    "Sales is the most influential feature in the "
    "profit prediction model, with approximately 58.18% "
    "feature importance. This highlights the importance "
    "of monitoring sales values when estimating profit."
)

# 2. Discount Insight
st.subheader("2. Discount Management")

st.warning(
    "Discount has approximately 16.05% feature importance. "
    "Businesses should monitor discount levels and examine "
    "whether heavily discounted orders remain profitable."
)

# 3. Product Performance Insight
st.subheader("3. Product Category Insights")

st.info(
    "Copiers, Binders, and Machines appear among the most "
    "important product sub-category features. Businesses "
    "can investigate their sales, profit margins, and "
    "discount patterns separately."
)

# 4. Machine Learning Insight
st.subheader("4. Profit Prediction Performance")

col1, col2, col3 = st.columns(3)

col1.metric("Selected Model", "Extra Trees")

col2.metric("MAE", "$22.01")

col3.metric("R² Score", "0.5749")

st.success(
    "The Extra Trees model performs better than the "
    "baseline model on the test dataset."
)

# 5. Business Recommendations
st.subheader("5. Business Recommendations")

st.markdown("""
- Monitor sales and profit together rather than focusing
  only on revenue.
- Review high-discount orders to identify possible
  profitability risks.
- Analyze the performance of important product
  sub-categories separately.
- Use machine learning predictions as decision-support
  estimates, not guaranteed outcomes.
- Continue monitoring model performance as new sales
  data becomes available.
""")

st.caption(
    "These observations are based on the current dataset "
    "and model results. Feature importance does not establish "
    "cause-and-effect relationships."
)
