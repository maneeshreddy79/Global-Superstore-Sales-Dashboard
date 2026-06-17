import pandas as pd

# Load Dataset
df = pd.read_csv(
    "data/superstore.csv",
    encoding="latin1"
)

# KPI Metrics
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()

print("\n===== BUSINESS KPI SUMMARY =====\n")

print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Total Customers: {total_customers:,}")

print("\n===== TOP REGIONS BY SALES =====\n")

region_sales = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print(region_sales)

print("\n===== CATEGORY PERFORMANCE =====\n")

category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print(category_sales)

print("\n===== TOP 10 PRODUCTS =====\n")

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products)

summary = pd.DataFrame({
    "Metric": [
        "Total Sales",
        "Total Profit",
        "Total Orders",
        "Total Customers"
    ],
    "Value": [
        total_sales,
        total_profit,
        total_orders,
        total_customers
    ]
})

summary.to_csv(
    "outputs/business_summary.csv",
    index=False
)

print("\nBusiness summary saved.")