import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Read cleaned data
data = pd.read_csv("data/processed/cleaned_data.csv")

# Select input columns
X = data[
    [
        "Days for shipping (real)",
        "Days for shipment (scheduled)",
        "Order Item Quantity",
        "Sales"
    ]
]

# Select output column
y = data["Late_delivery_risk"]

# Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create AI model
model = RandomForestClassifier(random_state=42)

# Train AI
model.fit(X_train, y_train)

# Make predictions
predictions = model.predict(X_test)

# Show accuracy
accuracy = accuracy_score(y_test, predictions)

# Save predictions
results = X_test.copy()
results["Actual"] = y_test
results["Predicted"] = predictions

results.to_csv("output/delay_predictions.csv", index=False)

print("Model Accuracy:", accuracy)
print("Predictions saved successfully!")