import pandas as pd

# Read dataset
data = pd.read_csv("data/raw/DataCoSupplyChainDataset.csv", encoding="latin1")

# Keep important columns
data = data[
    [
        "Days for shipping (real)",
        "Days for shipment (scheduled)",
        "Delivery Status",
        "Late_delivery_risk",
        "Shipping Mode",
        "Order Country",
        "Market",
        "Category Name",
        "Order Item Quantity",
        "Sales"
    ]
]

# Remove empty values
data = data.dropna()

# Save cleaned dataset
data.to_csv("data/processed/cleaned_data.csv", index=False)

# Show first 5 rows
print(data.head())

# Show dataset size
print("\nShape:", data.shape)

print("\nDataset cleaned and saved successfully!")