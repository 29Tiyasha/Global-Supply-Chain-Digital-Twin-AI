import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Read cleaned dataset
data = pd.read_csv("data/processed/cleaned_data.csv")

# Create a new target column
data["Low_Inventory"] = (data["Order Item Quantity"] > 3).astype(int)

# Input features
X = data[
    [
        "Sales",
        "Order Item Quantity",
        "Days for shipment (scheduled)"
    ]
]

# Output
y = data["Low_Inventory"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, predictions)

print("Inventory Prediction Accuracy:", accuracy)