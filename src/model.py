
# ============================================================
# PREDICTION OF ELECTRICITY ENERGY CONSUMPTION USING LSTM
# Nigerian National Electricity Demand - 2016
# ============================================================
# ------------------------------------------------------------
# 1. IMPORT REQUIRED LIBRARIES
# ------------------------------------------------------------
import os
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
# ------------------------------------------------------------
# 2. SET RANDOM SEEDS
# ------------------------------------------------------------
SEED = 42
np.random.seed(SEED)
random.seed(SEED)
tf.random.set_seed(SEED)
# ------------------------------------------------------------
# 3. LOAD DATASET
# ------------------------------------------------------------
file_path = "Nigeria National Demand Timeseries.xlsx"
data = pd.read_excel(file_path)
print("First five records:")
print(data.head())
print("\nDataset information:")
print(data.info())
print("\nDataset shape:")
print(data.shape)
# ------------------------------------------------------------
# 4. IDENTIFY DATASET COLUMNS
# ------------------------------------------------------------
print("\nAvailable columns:")
print(data.columns.tolist())
# ------------------------------------------------------------
# 5. CONVERT DATE/TIME COLUMN
# ------------------------------------------------------------
# Replace the column name below if the dataset uses
# a different name for the timestamp column.
data["Timestamp"] = pd.to_datetime(
    data["Timestamp"],
    errors="coerce"
)
# Sort observations chronologically
data = data.sort_values("Timestamp")
# Remove rows where timestamp could not be interpreted
data = data.dropna(subset=["Timestamp"])
# ------------------------------------------------------------
# 6. CHECK FOR DUPLICATE TIMESTAMPS
# ------------------------------------------------------------
duplicate_count = data["Timestamp"].duplicated().sum()
print("\nNumber of duplicate timestamps:",
      duplicate_count)
# ------------------------------------------------------------
# 7. CHECK FOR MISSING VALUES
# ------------------------------------------------------------
print("\nMissing values:")
print(data.isnull().sum())
# ------------------------------------------------------------
# 8. SELECT TARGET VARIABLE
# ------------------------------------------------------------
# Unsuppressed national electricity demand is used
# as the forecasting target.
target_column = "National Demand (Unsuppressed)"
demand = data[target_column].astype(float)
# ------------------------------------------------------------
# 9. BASIC STATISTICS
# ------------------------------------------------------------
print("\nDemand statistics:")
print("Minimum demand:",
      demand.min(), "MW")
print("Maximum demand:",
      demand.max(), "MW")
print("Mean demand:",
      demand.mean(), "MW")
print("Standard deviation:",
      demand.std(), "MW")
# ------------------------------------------------------------
# 10. PLOT COMPLETE ELECTRICITY DEMAND SERIES
# ------------------------------------------------------------
plt.figure(figsize=(14, 6))
plt.plot(
    data["Timestamp"],
    demand
)
plt.title(
    "Nigeria National Electricity Demand - 2016"
)
plt.xlabel("Date")
plt.ylabel("Electricity Demand (MW)")
plt.grid(True)
plt.tight_layout()
plt.savefig(
    "electricity_demand_2016.png",
    dpi=300
)
plt.show()
# ------------------------------------------------------------
# 11. CONVERT DEMAND TO NUMPY ARRAY
# ------------------------------------------------------------
values = demand.values.reshape(-1, 1)
# ------------------------------------------------------------
# 12. CHRONOLOGICAL TRAIN/TEST SPLIT
# ------------------------------------------------------------
train_size = int(len(values) * 0.80)
train_data = values[:train_size]
test_data = values[train_size:]
print("\nTraining observations:",
      len(train_data))
print("Testing observations:",
      len(test_data))
# ------------------------------------------------------------
# 13. NORMALIZE DATA
# -----------------------------------------------------------
scaler = MinMaxScaler(
    feature_range=(0, 1)
)
# IMPORTANT:
# Fit scaler only on training data.
train_scaled = scaler.fit_transform(
    train_data
)
test_scaled = scaler.transform(
    test_data
)
# ------------------------------------------------------------
# 14. CREATE SEQUENCES
# ------------------------------------------------------------
def create_sequences(data, window_size):
    X = []
    y = []
    for i in range(
        window_size,
        len(data)
    ):
        X.append(
            data[i - window_size:i]
        )
        y.append(
            data[i]
        )
    return (
        np.array(X),
        np.array(y)
    )
# Previous 24 hours are used
# to predict the next hour.
LOOK_BACK = 24
# ------------------------------------------------------------
# 15. CREATE TRAINING SEQUENCES
# ------------------------------------------------------------
X_train, y_train = create_sequences(
    train_scaled,
    LOOK_BACK
)
# ------------------------------------------------------------
# 16. CREATE TEST SEQUENCES
# ------------------------------------------------------------
# Include the last 24 observations from the
# training data so that the first test prediction
# has the required historical context.
combined_test = np.concatenate(
    (
        train_scaled[-LOOK_BACK:],
        test_scaled
    ),
    axis=0
)
X_test, y_test = create_sequences(
    combined_test,
    LOOK_BACK
)
print("\nTraining input shape:",
      X_train.shape)
print("Training target shape:",
      y_train.shape)
print("Testing input shape:",
      X_test.shape)
print("Testing target shape:",
      y_test.shape)
# ------------------------------------------------------------
# 17. BUILD LSTM MODEL
# ------------------------------------------------------------
model = Sequential()
model.add(
    LSTM(
        50,
        return_sequences=True,
        input_shape=(LOOK_BACK, 1)
    )
)
model.add(
    LSTM(50)
)
model.add(
    Dense(1)
)
# ------------------------------------------------------------
# 18. COMPILE MODEL
# ------------------------------------------------------------
model.compile(
    optimizer="adam",
    loss="mse"
)
# ------------------------------------------------------------
# 19. DISPLAY MODEL ARCHITECTURE
# ------------------------------------------------------------
print("\nModel architecture:")
model.summary()
# ------------------------------------------------------------
# 20. TRAIN MODEL
# ------------------------------------------------------------
history = model.fit(
    X_train,
    y_train,
    epochs=20,
    batch_size=32,
    validation_data=(
        X_test,
        y_test
    ),
   shuffle=False,
    verbose=1
)
# ------------------------------------------------------------
# 21. GENERATE PREDICTIONS
# ------------------------------------------------------------
predictions_scaled = model.predict(
    X_test
)
# ------------------------------------------------------------
# 22. CONVERT PREDICTIONS BACK TO MW
# ------------------------------------------------------------
predictions = scaler.inverse_transform(
    predictions_scaled
)
actual = scaler.inverse_transform(
    y_test
)

# Flatten arrays
actual = actual.flatten()
predictions = predictions.flatten()
# ------------------------------------------------------------
# 23. CALCULATE PERFORMANCE METRICS
# ------------------------------------------------------------
mae = mean_absolute_error(
    actual,
    predictions
)
mse = mean_squared_error(
    actual,
    predictions
)
rmse = np.sqrt(mse)
print("\n======================================")
print("MODEL PERFORMANCE")
print("======================================")
print(
    f"MAE  : {mae:.2f} MW"
)
print(
    f"MSE  : {mse:.2f} MW²"
)
print(
    f"RMSE : {rmse:.2f} MW"
)
print(
    f"Test observations: {len(actual)}"
)
# ------------------------------------------------------------
# 24. TRAINING AND VALIDATION LOSS
# ------------------------------------------------------------
plt.figure(figsize=(10, 5))
plt.plot(
    history.history["loss"],
    label="Training Loss"
)
plt.plot(
    history.history["val_loss"],
    label="Validation Loss"
)
plt.title(
    "LSTM Training and Validation Loss"
)
plt.xlabel("Epoch")
plt.ylabel("MSE Loss")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(
    "training_validation_loss.png",
    dpi=300
)
plt.show()
# ------------------------------------------------------------
# 25. ACTUAL VS PREDICTED - FULL TEST PERIOD
# ------------------------------------------------------------
plt.figure(figsize=(14, 6))
plt.plot(
    actual,
    label="Actual Demand"
)
plt.plot(
    predictions,
    label="Predicted Demand"
)
plt.title(
    "Actual vs Predicted Nigerian Electricity Demand"
)
plt.xlabel(
    "Test Observation (Hourly)"
)
plt.ylabel(
    "Electricity Demand (MW)"
)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(
    "actual_vs_predicted_full_test.png",
    dpi=300
)
plt.show()
# ------------------------------------------------------------
# 26. FIRST WEEK OF TEST PERIOD
# ------------------------------------------------------------
first_week = 168
plt.figure(figsize=(14, 6))
plt.plot(
    actual[:first_week],
    label="Actual Demand"
)
plt.plot(
    predictions[:first_week],
    label="Predicted Demand"
)
plt.title(
    "Actual vs Predicted Demand - First Week of Test Set"
)
plt.xlabel(
    "Hourly Observation"
)
plt.ylabel(
    "Electricity Demand (MW)"
)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(
    "actual_vs_predicted_first_week.png",
    dpi=300
)
plt.show()
# ------------------------------------------------------------
# 27. CREATE PREDICTION TABLE
# ------------------------------------------------------------
results = pd.DataFrame({
    "Actual_Demand_MW":
        actual,
    "Predicted_Demand_MW":
        predictions,
    "Absolute_Error_MW":
        np.abs(
            actual - predictions
        )
})
print("\nFirst 20 predictions:")

print(
    results.head(20)
)
# ------------------------------------------------------------
# 28. SAVE PREDICTION RESULTS
# ------------------------------------------------------------
results.to_csv(
    "lstm_predictions.csv",
    index=False
)
# ------------------------------------------------------------
# 29. SAVE PERFORMANCE METRICS
# ------------------------------------------------------------
metrics = pd.DataFrame({
    "Metric": [
        "MAE",
        "MSE",
        "RMSE"
    ],
    "Value": [
       mae,
        mse,
        rmse
    ],
    "Unit": [
        "MW",
        "MW²",
        "MW"
    ]
})
metrics.to_csv(
    "lstm_metrics.csv",
    index=False
)
# ------------------------------------------------------------
# 30. SAVE TRAINING HISTORY
# ------------------------------------------------------------
training_history = pd.DataFrame({
    "Epoch":
        range(
            1,
            len(
                history.history["loss"]
            ) + 1
        ),
    "Training_Loss":
        history.history["loss"],
    "Validation_Loss":
        history.history["val_loss"]
})
training_history.to_csv(
    "training_history.csv",
    index=False
)
# ------------------------------------------------------------
# 31. FINAL SUMMARY
# ------------------------------------------------------------
print("\n======================================")
print("EXPERIMENT COMPLETED")
print("======================================")
print(
    f"Dataset observations : {len(values)}"
)
print(
    f"Training observations: {len(train_data)}"
)
print(
    f"Testing observations : {len(actual)}"
)
print(
    f"Look-back window     : {LOOK_BACK} hours"
)
print(
    "LSTM layers          : 2"
)
print(
    "LSTM units           : 50 + 50"
)
print(
    "Epochs               : 20"
)
print(
    "Batch size           : 32"
)
print(
    f"MAE                  : {mae:.2f} MW"
)
print(
    f"MSE                  : {mse:.2f} MW²"
)
print(
    f"RMSE                 : {rmse:.2f} MW"
)
print("\nResults saved successfully.")

