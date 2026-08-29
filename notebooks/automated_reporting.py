# ============================================================
# Automated Data Cleaning & Reporting
# Thiranex - Data Analytics Internship
# ============================================================

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# 1. Paths
# ------------------------------------------------------------

DATA_PATH = "../data/messy_sales_reporting_dataset.csv"
OUTPUT_DATA = "../data/cleaned_sales_data.csv"
REPORT_PATH = "../data/automated_summary_report.csv"
VISUALS_PATH = "../visuals"

os.makedirs(VISUALS_PATH, exist_ok=True)


# ------------------------------------------------------------
# 2. Load Data
# ------------------------------------------------------------

df = pd.read_csv(DATA_PATH)

print("=" * 60)
print("AUTOMATED DATA CLEANING & REPORTING")
print("=" * 60)

print("\nOriginal Dataset:")
print(f"Rows    : {len(df)}")
print(f"Columns : {len(df.columns)}")


# ------------------------------------------------------------
# 3. Initial Data Quality Report
# ------------------------------------------------------------

initial_rows = len(df)
initial_duplicates = df.duplicated().sum()
initial_missing = df.isnull().sum().sum()

print("\nINITIAL DATA QUALITY")
print("-" * 40)
print(f"Missing Values : {initial_missing}")
print(f"Duplicate Rows : {initial_duplicates}")


# ------------------------------------------------------------
# 4. Standardize Column Names
# ------------------------------------------------------------

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)


# ------------------------------------------------------------
# 5. Clean Text Columns
# ------------------------------------------------------------

text_columns = [
    "customer_name",
    "city",
    "gender",
    "category"
]

for column in text_columns:
    df[column] = df[column].astype("string").str.strip()


# ------------------------------------------------------------
# 6. Standardize Categories
# ------------------------------------------------------------

df["city"] = df["city"].str.title()

df["gender"] = (
    df["gender"]
    .str.strip()
    .str.lower()
    .replace({
        "m": "Male",
        "male": "Male",
        "f": "Female",
        "female": "Female"
    })
)

df["category"] = df["category"].str.title()


# ------------------------------------------------------------
# 7. Convert Data Types
# ------------------------------------------------------------

df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="coerce"
)

df["orders"] = pd.to_numeric(
    df["orders"],
    errors="coerce"
)

df["sales"] = pd.to_numeric(
    df["sales"],
    errors="coerce"
)

df["rating"] = pd.to_numeric(
    df["rating"],
    errors="coerce"
)


# ------------------------------------------------------------
# 8. Handle Missing Values
# ------------------------------------------------------------

# Numerical columns → median
df["sales"] = df["sales"].fillna(df["sales"].median())
df["rating"] = df["rating"].fillna(df["rating"].median())
df["orders"] = df["orders"].fillna(df["orders"].median())

# Categorical columns → mode
for column in ["city", "gender", "category"]:
    df[column] = df[column].fillna(df[column].mode()[0])

# Date → most common date
df["order_date"] = df["order_date"].fillna(
    df["order_date"].mode()[0]
)


# ------------------------------------------------------------
# 9. Remove Duplicate Records
# ------------------------------------------------------------

duplicates_removed = df.duplicated().sum()

df = df.drop_duplicates().reset_index(drop=True)


# ------------------------------------------------------------
# 10. Data Validation
# ------------------------------------------------------------

# Ratings should be between 1 and 5
df["rating"] = df["rating"].clip(1, 5)

# Orders cannot be negative
df["orders"] = df["orders"].clip(lower=0)

# Sales cannot be negative
df["sales"] = df["sales"].clip(lower=0)


# ------------------------------------------------------------
# 11. Create Additional Analytical Columns
# ------------------------------------------------------------

df["year"] = df["order_date"].dt.year
df["month"] = df["order_date"].dt.month
df["month_name"] = df["order_date"].dt.strftime("%B")

df["sales_per_order"] = (
    df["sales"] / df["orders"].replace(0, np.nan)
)

df["sales_per_order"] = df["sales_per_order"].fillna(0)


# ------------------------------------------------------------
# 12. Final Data Quality Check
# ------------------------------------------------------------

final_missing = df.isnull().sum().sum()
final_duplicates = df.duplicated().sum()

print("\nFINAL DATA QUALITY")
print("-" * 40)
print(f"Rows After Cleaning : {len(df)}")
print(f"Missing Values      : {final_missing}")
print(f"Duplicate Rows      : {final_duplicates}")
print(f"Duplicates Removed  : {duplicates_removed}")


# ------------------------------------------------------------
# 13. Generate Summary Report
# ------------------------------------------------------------

summary = pd.DataFrame({
    "Metric": [
        "Original Rows",
        "Cleaned Rows",
        "Duplicates Removed",
        "Missing Values Before Cleaning",
        "Missing Values After Cleaning",
        "Total Sales",
        "Total Orders",
        "Average Sales",
        "Average Rating",
        "Average Sales Per Order"
    ],
    "Value": [
        initial_rows,
        len(df),
        duplicates_removed,
        initial_missing,
        final_missing,
        df["sales"].sum(),
        df["orders"].sum(),
        df["sales"].mean(),
        df["rating"].mean(),
        df["sales_per_order"].mean()
    ]
})

summary.to_csv(
    REPORT_PATH,
    index=False
)


# ------------------------------------------------------------
# 14. Sales by Category
# ------------------------------------------------------------

category_sales = (
    df.groupby("category")["sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

category_sales.plot(
    kind="bar"
)

plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    os.path.join(
        VISUALS_PATH,
        "sales_by_category.png"
    )
)

plt.show()


# ------------------------------------------------------------
# 15. Sales by City
# ------------------------------------------------------------

city_sales = (
    df.groupby("city")["sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

city_sales.plot(
    kind="bar"
)

plt.title("Sales by City")
plt.xlabel("City")
plt.ylabel("Sales")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    os.path.join(
        VISUALS_PATH,
        "sales_by_city.png"
    )
)

plt.show()


# ------------------------------------------------------------
# 16. Monthly Sales Trend
# ------------------------------------------------------------

monthly_sales = (
    df.groupby("order_date")["sales"]
    .sum()
    .sort_index()
)

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o"
)

plt.title("Sales Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()

plt.savefig(
    os.path.join(
        VISUALS_PATH,
        "sales_trend.png"
    )
)

plt.show()


# ------------------------------------------------------------
# 17. Rating Distribution
# ------------------------------------------------------------

plt.figure(figsize=(9, 6))

plt.hist(
    df["rating"],
    bins=10
)

plt.title("Customer Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Records")

plt.tight_layout()

plt.savefig(
    os.path.join(
        VISUALS_PATH,
        "rating_distribution.png"
    )
)

plt.show()


# ------------------------------------------------------------
# 18. Export Clean Dataset
# ------------------------------------------------------------

df.to_csv(
    OUTPUT_DATA,
    index=False
)


# ------------------------------------------------------------
# 19. Automated Business Insights
# ------------------------------------------------------------

best_category = category_sales.idxmax()
best_city = city_sales.idxmax()

print("\n" + "=" * 60)
print("AUTOMATED BUSINESS REPORT")
print("=" * 60)

print(
    f"\nTotal Sales          : ₹{df['sales'].sum():,.2f}"
)

print(
    f"Total Orders         : {df['orders'].sum():,.0f}"
)

print(
    f"Average Rating       : {df['rating'].mean():.2f}"
)

print(
    f"Top Category         : {best_category}"
)

print(
    f"Top City             : {best_city}"
)

print(
    f"Average Sales/Order  : ₹{df['sales_per_order'].mean():,.2f}"
)


# ------------------------------------------------------------
# 20. Completion
# ------------------------------------------------------------

print("\nFiles generated successfully:")
print("✓ cleaned_sales_data.csv")
print("✓ automated_summary_report.csv")
print("✓ sales_by_category.png")
print("✓ sales_by_city.png")
print("✓ sales_trend.png")
print("✓ rating_distribution.png")

print("\nAutomated data cleaning and reporting completed!")