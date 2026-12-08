
import pandas as pd
import matplotlib.pyplot as plt
# Load the cleaned dataset
df = pd.read_csv("01_Dataset/Cleaned_Superstore.csv")

# Convert order date into date format
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Basic information about the dataset
print("\n----- DATASET OVERVIEW -----")

print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("Total orders:", df["Order ID"].nunique())
print("Total customers:", df["Customer ID"].nunique())

# Calculate overall sales and profit
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()

profit_margin = (total_profit / total_sales) * 100

print("\n----- BUSINESS PERFORMANCE -----")

print("Total Sales: $", round(total_sales, 2))
print("Total Profit: $", round(total_profit, 2))
print("Total Quantity Sold:", total_quantity)
print("Profit Margin:", round(profit_margin, 2), "%")

# Sales and profit by category
print("\n----- CATEGORY PERFORMANCE -----")

category_analysis = df.groupby("Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Quantity_Sold=("Quantity", "sum")
).round(2)

print(category_analysis.sort_values(
    by="Total_Sales", ascending=False
))

# Sales and profit by region
print("\n----- REGIONAL PERFORMANCE -----")

region_analysis = df.groupby("Region").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).round(2)

print(region_analysis.sort_values(
    by="Total_Profit", ascending=False
))

# Find the top five products by sales
print("\n----- TOP 5 PRODUCTS BY SALES -----")

top_products = df.groupby("Product Name")["Sales"].sum()

print(top_products.sort_values(
    ascending=False
).head(5).round(2))

# Check product profitability
print("\n----- PRODUCT PROFITABILITY -----")

product_analysis = df.groupby("Product Name").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)

# Find the five most profitable products
print("\nTop 5 Most Profitable Products:")

print(
    product_analysis.sort_values(
        by="Total_Profit", ascending=False
    ).head(5).round(2)
)

# Find the five products with the lowest profit
print("\nBottom 5 Products by Profit:")

print(
    product_analysis.sort_values(
        by="Total_Profit", ascending=True
    ).head(5).round(2)
)

# Count products that are making a loss
loss_products = product_analysis[
    product_analysis["Total_Profit"] < 0
]

print("\nNumber of Loss-Making Products:")
print(len(loss_products))

# Monthly sales analysis
print("\n----- MONTHLY SALES TREND -----")

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

print(monthly_sales.round(2))

print("\nExploratory data analysis completed!")

# --------------------------------
# DISCOUNT IMPACT ANALYSIS
# --------------------------------

print("\n----- DISCOUNT IMPACT ANALYSIS -----")

discount_analysis = df.groupby("Discount").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
)

print(discount_analysis.round(2))

# --------------------------------
# SUB-CATEGORY PERFORMANCE
# --------------------------------

print("\n----- SUB-CATEGORY PERFORMANCE -----")

subcategory_analysis = df.groupby("Sub-Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
)

print(
    subcategory_analysis.sort_values(
        by="Total_Profit",
        ascending=False
    ).round(2)
)

# --------------------------------
# CUSTOMER SEGMENT ANALYSIS
# --------------------------------

print("\n----- CUSTOMER SEGMENT ANALYSIS -----")

segment_analysis = df.groupby("Segment").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
)

print(segment_analysis.round(2))

# --------------------------------
# SHIPPING MODE ANALYSIS
# --------------------------------

print("\n----- SHIPPING MODE ANALYSIS -----")

shipping_analysis = df.groupby("Ship Mode").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
)

print(
    shipping_analysis.sort_values(
        by="Total_Sales",
        ascending=False
    ).round(2)
)

# --------------------------------
# SALES BY CATEGORY - BAR CHART
# --------------------------------

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))

category_sales.plot(kind="bar")

plt.title("Total Sales by Category")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()
