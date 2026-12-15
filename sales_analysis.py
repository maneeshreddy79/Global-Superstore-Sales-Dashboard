import pandas as pd

# Load Dataset
df = pd.read_csv(
    "data/superstore.csv",
    encoding="latin1"
)

# ===== DATA QUALITY CHECKS =====
print("\n===== DATA QUALITY CHECKS =====\n")
print("Rows, columns:", df.shape)
print("Duplicate rows:", df.duplicated().sum())
missing = df.isna().sum()
print("Columns with missing values:")
print(missing[missing > 0])

# KPI Metrics
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()

print("\n===== BUSINESS KPI SUMMARY =====\n")

print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Profit Margin: {total_profit / total_sales * 100:.1f}%")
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

# ===== PROFIT MARGIN BY SUB-CATEGORY =====
print("\n===== MARGIN BY SUB-CATEGORY =====\n")

sub = df.groupby("Sub-Category")[["Sales", "Profit"]].sum()
sub["Margin %"] = sub["Profit"] / sub["Sales"] * 100
sub = sub.sort_values("Margin %")
print(sub.round(1))
sub.round(2).to_csv("outputs/margin_by_subcategory.csv")

# ===== MARGIN BY REGION =====
print("\n===== MARGIN BY REGION =====\n")

reg = df.groupby("Region")[["Sales", "Profit"]].sum()
reg["Margin %"] = reg["Profit"] / reg["Sales"] * 100
print(reg.sort_values("Margin %").round(1))

# ===== DISCOUNT IMPACT =====
print("\n===== DISCOUNT IMPACT ON PROFIT =====\n")

df["Discount Band"] = pd.cut(
    df["Discount"],
    [-0.01, 0, 0.2, 0.4, 1.0],
    labels=["0%", "0-20%", "20-40%", ">40%"]
)
disc = df.groupby("Discount Band", observed=True).agg(
    Line_Items=("Sales", "size"),
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
)
disc["Margin %"] = disc["Profit"] / disc["Sales"] * 100
print(disc.round(1))
disc.round(2).to_csv("outputs/discount_impact.csv")

# ===== LOSS-MAKING LINE ITEMS =====
loss = df[df["Profit"] < 0]
print(f"\nLoss-making line items: {len(loss):,} of {len(df):,}")
print(f"Total loss: ${loss['Profit'].sum():,.0f}")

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
