import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error
import joblib
import os
import numpy as np

# -----------------------------
# Paths
# -----------------------------
DATA_PATH = "data/energy_data.csv"
MODEL_PATH = "app/model/energy_model.pkl"

os.makedirs("app/model", exist_ok=True)

# -----------------------------
# Load dataset
# -----------------------------
print("📥 Loading dataset...")
data = pd.read_csv(DATA_PATH)

# -----------------------------
# Split Features and Target
# -----------------------------
X = data.drop("target", axis=1)
y = data["target"]

# -----------------------------
# Train / Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -----------------------------
# Train Model
# -----------------------------
print("🧠 Training Random Forest model...")
model = RandomForestRegressor(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# -----------------------------
# Predictions
# -----------------------------
y_pred = model.predict(X_test)

# -----------------------------
# Evaluation
# -----------------------------
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print("📊 Model Evaluation Results:")
print(f"MAE  (Mean Absolute Error): {mae}")
print(f"RMSE (Root Mean Squared Error): {rmse}")

# -----------------------------
# Save Model
# -----------------------------
joblib.dump(model, MODEL_PATH)
print("✅ Model saved at:", MODEL_PATH)
