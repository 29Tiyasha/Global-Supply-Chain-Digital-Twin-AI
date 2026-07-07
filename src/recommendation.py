import pandas as pd

# Read supplier risk data
data = pd.read_csv("output/supplier_risk.csv")

# Create recommendation column
data["Recommendation"] = "Continue"

# Change recommendation for risky suppliers
data.loc[data["Supplier_Risk"] >= 2, "Recommendation"] = "Review Supplier"

# Show first 5 rows
print(data[["Supplier_Risk", "Recommendation"]].head())

# Save results
data.to_csv("output/final_supply_chain_report.csv", index=False)

print("Recommendations created successfully!")