import pandas as pd

# Create sales data
sales = []

for i in range(60):
    sales.append({
        "Store": ["Store A", "Store B", "Store C"][i % 3],
        "Category": ["Food", "Clothing", "Electronics"][i % 3],
        "Units": (i % 5) + 1,
        "Price": 20 + (i % 10) * 5,
        "Cost": 10 + (i % 5) * 3
    })

# Create DataFrame
df = pd.DataFrame(sales)

# Calculate Revenue and Net Revenue
df["Revenue"] = df["Units"] * df["Price"]
df["Net_Revenue"] = df["Revenue"] - df["Cost"]

# Filter sales
filtered = df[df["Revenue"] > 50]
print("Filtered Sales:")
print(filtered)

# Sort by revenue
print("\nSorted Sales:")
print(df.sort_values("Revenue", ascending=False))

# Group by store
print("\nStore Summary:")
print(df.groupby("Store")[["Revenue", "Net_Revenue"]].agg(["sum", "mean"]))

# Count categories
print("\nCategory Counts:")
print(df["Category"].value_counts())

# Apply a function
df["Sales Level"] = df["Revenue"].apply(
    lambda x: "High" if x > 100 else "Low"
)

print("\nSales Levels:")
print(df[["Revenue", "Sales Level"]])

# Find best performing store
best_store = df.groupby("Store")["Net_Revenue"].sum().idxmax()

print("\nBest Performing Store:", best_store)