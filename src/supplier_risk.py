import pandas as pd

# Read cleaned dataset
data = pd.read_csv("data/processed/cleaned_data.csv")

# Create Supplier Risk Score
data["Supplier_Risk"] = (
    data["Late_delivery_risk"] +
    (data["Days for shipping (real)"] > data["Days for shipment (scheduled)"]).astype(int)
)

# Save result
data.to_csv("output/supplier_risk.csv", index=False)

# Show first 5 rows
print(data[["Late_delivery_risk", "Supplier_Risk"]].head())

print("Supplier Risk Score created successfully!")