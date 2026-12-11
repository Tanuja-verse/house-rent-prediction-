
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Load dataset
data = pd.read_csv("data/bangalore_1bhk_rent.csv")

# Input factors
X = data.drop("monthly_rent_inr", axis=1)

# Target variable
y = data["monthly_rent_inr"]

# Categorical columns
categorical = [
    "location",
    "furnishing",
    "parking",
    "property_type"
]

# Numerical columns
numerical = [
    "area_sqft",
    "floor_number",
    "total_floors",
    "building_age",
    "bathrooms",
    "metro_distance_km"
]

# Convert categorical data
preprocessor = ColumnTransformer([
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
    ("num", "passthrough", numerical)
])

# Random Forest model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(
        n_estimators=100,
        random_state=42
    ))
])

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

print("Model trained successfully!")
print("Mean Absolute Error:", mean_absolute_error(y_test, predictions))
print("R2 Score:", r2_score(y_test, predictions))

# Save trained model
joblib.dump(model, "ml/rent_model.joblib")

print("Model saved successfully!")
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

data_path = BASE_DIR / "data" / "bangalore_1bhk_rent.csv"

data = pd.read_csv(data_path)
