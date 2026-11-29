# Self-Assessment
#
# 1. The most ambiguous decision is whether to drop, fill, or flag missing values. Before making that decision on real data, I would want to 
# know why the values are missing and how important the column is to the analysis. I would also want to understand the business context and 
# how the data will be used.
#
# 2. I believe my comments explain both what I did and why I did it. For example, I filled missing quantity_sold values with the mean because 
# it is a numeric column with relatively few missing values, while I removed rows missing order_id or order_date because those fields are 
# essential identifiers.
#
# 3. After running describe(), the most surprising finding was the maximum quantity_sold value of 9999. Since the 75th percentile was only 7 
# units,this value appeared to be an extreme outlier and likely a data-entry error. It had a significant impact on the summary statistics and 
# revenue values.

# --- Exercise 1 ---
import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

print(df.info())
print()
print(df.isnull().sum())

# Exercise 1 Observations
# 1. Order ID has 31 missing values and is an essential identifier.
# 2. Order Date has 25 missing values and is stored as a string.
# 3. Region has 111 missing values.
# 4. Customer ID has 362 missing values.
# 5. Unit Price is stored as a string instead of a numeric type.
# 6. Quantity Sold has 94 missing values.

# --- Exercise 2 ---
df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns)

# --- Exercise 3 ---
print("Shape before cleaning:", df.shape)

# Fill numeric column missing values with the mean
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# Drop rows missing essential identifiers
df = df.dropna(subset=["order_id", "order_date"])

print("Shape after cleaning:", df.shape)

print()
print(df.isnull().sum())

# Filling missing quantity_sold values with the column mean because it is a numeric column with relatively few missing values.
# Dropping rows missing order_id or order_date because these are essential identifiers and records without them are unusable.

# --- Exercise 4 ---
# Convert order_date to datetime
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print("Bad dates converted to NaT:", df["order_date"].isna().sum())

# Clean unit_price
df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

# Convert quantity_sold to integer
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Create revenue column
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print()
print(df.dtypes)

# --- Exercise 5 ---
print()
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

# --- Exercise 6 ---
print()
print(df.describe())

# Exercise 6 Observations
# The maximum quantity_sold value is 9999, which is suspicious because the 75th percentile is only 7 units sold.
#
# This extreme outlier is likely a data-entry error and can distort summary statistics such as the mean and revenue calculations.
#
# We will remove rows where quantity_sold equals 9999.

df = df[df["quantity_sold"] != 9999]

print("Shape after removing outlier:", df.shape)

# --- Exercise 7 ---
df.to_csv("data/clean_sales.csv", index=False)

check_df = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print()
print(check_df.info())