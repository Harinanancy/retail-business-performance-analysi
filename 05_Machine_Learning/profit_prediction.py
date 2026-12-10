
# =====================================================
# RETAIL BUSINESS PERFORMANCE & PROFITABILITY ANALYSIS
# MACHINE LEARNING - PROFIT PREDICTION
# =====================================================

# 1. IMPORT REQUIRED LIBRARIES

import joblib
import pandas as pd
import numpy as np

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor
from sklearn.dummy import DummyRegressor
from sklearn.base import clone

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

print("Libraries imported successfully!")


# 2. LOAD DATASET

project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder
    / "01_Dataset"
    / "Cleaned_Superstore.csv"
)

try:
    df = pd.read_csv(file_path, encoding="latin1")

except UnicodeDecodeError:
    df = pd.read_csv(
        file_path,
        encoding="utf-8",
        encoding_errors="replace"
    )

print("\nDataset loaded successfully!")
print("Dataset shape:", df.shape)

print("\nFirst 5 records:")
print(df.head())


# 3. DATA PREPARATION

df.columns = df.columns.str.strip()

# Convert date column
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

# Remove invalid dates
df = df.dropna(subset=["Order Date"]).copy()

# Convert numerical columns
numeric_columns = [
    "Sales",
    "Quantity",
    "Discount",
    "Profit"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

# Remove rows with missing required values
df = df.dropna(
    subset=numeric_columns
).copy()

# Create date features
df["Order Month"] = df["Order Date"].dt.month
df["Order Year"] = df["Order Date"].dt.year

print("\nData preparation completed!")
print("Cleaned dataset shape:", df.shape)


# 4. PROFIT OUTLIER ANALYSIS

print("\n----- PROFIT OUTLIER ANALYSIS -----")

print("Minimum Profit:", df["Profit"].min())
print("Maximum Profit:", df["Profit"].max())

print("\nProfit Percentiles:")
print(
    df["Profit"].quantile(
        [0, 0.01, 0.05, 0.25, 0.50, 0.75, 0.95, 0.99, 1]
    )
)

print("\nLowest 10 Profit Records:")
print(
    df.nsmallest(
        10, "Profit"
    )[["Sales", "Discount", "Quantity", "Profit"]]
)

print("\nHighest 10 Profit Records:")
print(
    df.nlargest(
        10, "Profit"
    )[["Sales", "Discount", "Quantity", "Profit"]]
)

# We retain genuine extreme values.
# No outliers are removed in this experiment.


# 5. SELECT INPUT FEATURES AND TARGET

numerical_features = [
    "Sales",
    "Quantity",
    "Discount",
    "Order Month",
    "Order Year"
]

categorical_features = [
    "Category",
    "Sub-Category",
    "Region",
    "Segment",
    "Ship Mode",
    "State"
]

selected_features = numerical_features + categorical_features

X = df[selected_features].copy()

y = df["Profit"].copy()

print("\nFeatures selected successfully!")
print("Input data shape:", X.shape)
print("Target data shape:", y.shape)


# 6. SPLIT DATA INTO TRAINING AND TESTING

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nData splitting completed!")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))


# 7. CREATE PREPROCESSING SYSTEM

preprocessor = ColumnTransformer(
    transformers=[
        (
            "num",
            "passthrough",
            numerical_features
        ),
        (
            "cat",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ]
)

print("\nPreprocessing system created successfully!")


# 8. CREATE MACHINE LEARNING MODELS

models = {

    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    ),

    "Tuned Random Forest": RandomForestRegressor(
        n_estimators=300,
        min_samples_leaf=2,
        max_features=0.8,
        random_state=42,
        n_jobs=-1
    ),

    "Extra Trees": ExtraTreesRegressor(
        n_estimators=300,
        min_samples_leaf=2,
        max_features=0.8,
        random_state=42,
        n_jobs=-1
    )
}


# 9. TRAIN AND EVALUATE ALL MODELS

results = []
trained_models = {}

for name, algorithm in models.items():

    print(f"\nTraining {name}...")

    pipeline = Pipeline(
        steps=[
            ("preprocessor", clone(preprocessor)),
            ("regressor", algorithm)
        ]
    )

    # Train model
    pipeline.fit(X_train, y_train)

    # Generate predictions
    predictions = pipeline.predict(X_test)

    # Calculate evaluation metrics
    mae = mean_absolute_error(
        y_test,
        predictions
    )

    mse = mean_squared_error(
        y_test,
        predictions
    )

    rmse = np.sqrt(mse)

    r2 = r2_score(
        y_test,
        predictions
    )

    results.append({
        "Model": name,
        "MAE": mae,
        "MSE": mse,
        "RMSE": rmse,
        "R2 Score": r2
    })

    trained_models[name] = pipeline

    print(f"\n{name} results:")
    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))
    print("R2 Score:", round(r2, 4))


# 10. COMPARE ALL MODELS

comparison_df = pd.DataFrame(results)

comparison_df = comparison_df.sort_values(
    by="MAE",
    ascending=True
).reset_index(drop=True)

print("\n----- MODEL COMPARISON RESULTS -----")
print(comparison_df.to_string(index=False))

# Save comparison results
comparison_path = (
    project_folder
    / "05_Machine_Learning"
    / "model_comparison.csv"
)

comparison_df.to_csv(
    comparison_path,
    index=False
)


# 11. SELECT BEST MODEL BASED ON MAE

best_model_name = comparison_df.iloc[0]["Model"]

best_model = trained_models[best_model_name]

print("\n----- SELECTED MODEL -----")
print("Best model based on MAE:", best_model_name)


# 12. GENERATE FINAL PREDICTIONS

y_pred = best_model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = np.sqrt(mse)

r2 = r2_score(y_test, y_pred)

prediction_results = pd.DataFrame({
    "Actual Profit": y_test.values,
    "Predicted Profit": y_pred
})

print("\n----- ACTUAL VS PREDICTED PROFIT -----")
print(prediction_results.head(10))


# 13. BASELINE MODEL COMPARISON

baseline_model = DummyRegressor(
    strategy="mean"
)

baseline_model.fit(
    X_train,
    y_train
)

baseline_predictions = baseline_model.predict(
    X_test
)

baseline_mae = mean_absolute_error(
    y_test,
    baseline_predictions
)

baseline_rmse = np.sqrt(
    mean_squared_error(
        y_test,
        baseline_predictions
    )
)

baseline_r2 = r2_score(
    y_test,
    baseline_predictions
)

print("\n----- BASELINE MODEL PERFORMANCE -----")

print("Baseline MAE:", round(baseline_mae, 2))
print("Baseline RMSE:", round(baseline_rmse, 2))
print("Baseline R2 Score:", round(baseline_r2, 4))


# 14. FINAL MODEL PERFORMANCE

print("\n----- FINAL MODEL PERFORMANCE -----")

print("Selected Model:", best_model_name)
print("MAE:", round(mae, 2))
print("MSE:", round(mse, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 4))

print("\n----- FINAL MODEL VS BASELINE -----")

print("Selected Model MAE:", round(mae, 2))
print("Baseline MAE:", round(baseline_mae, 2))

if mae < baseline_mae:
    print("Selected model has lower MAE than baseline.")
else:
    print("Baseline has lower MAE than selected model.")

if r2 > baseline_r2:
    print("Selected model has better R2 than baseline.")
else:
    print("Selected model has not improved R2 over baseline.")


# 15. SAVE SELECTED MACHINE LEARNING MODEL

model_folder = (
    project_folder
    / "05_Machine_Learning"
)

model_folder.mkdir(
    parents=True,
    exist_ok=True
)

model_path = (
    model_folder
    / "profit_model.pkl"
)

joblib.dump(
    best_model,
    model_path
)

print("\nSelected Machine Learning model saved!")
print("Model:", best_model_name)
print("Saved location:", model_path)

# 16. FEATURE IMPORTANCE ANALYSIS

print("\n----- FEATURE IMPORTANCE ANALYSIS -----")

# Get the trained preprocessing system
trained_preprocessor = best_model.named_steps["preprocessor"]

# Get the trained Extra Trees algorithm
trained_regressor = best_model.named_steps["regressor"]

# Get feature names after preprocessing
feature_names = trained_preprocessor.get_feature_names_out()

# Get feature importance values
importance_values = trained_regressor.feature_importances_

# Create feature importance DataFrame
feature_importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importance_values
})

# Sort features by importance
feature_importance_df = feature_importance_df.sort_values(
    by="Importance",
    ascending=False
).reset_index(drop=True)

# Save feature importance results
feature_importance_path = (
    model_folder / "feature_importance.csv"
)

feature_importance_df.to_csv(
    feature_importance_path,
    index=False
)

# Display top 15 important features
print("\nTop 15 Important Features:")
print(feature_importance_df.head(15).to_string(index=False))

print("\nFeature importance saved:", feature_importance_path)



# 16. SAVE MODEL PERFORMANCE METRICS

metrics = pd.DataFrame({
    "Metric": [
        "Selected Model",
        "MAE",
        "MSE",
        "RMSE",
        "R2 Score",
        "Baseline MAE",
        "Baseline RMSE",
        "Baseline R2 Score"
    ],

    "Value": [
        best_model_name,
        mae,
        mse,
        rmse,
        r2,
        baseline_mae,
        baseline_rmse,
        baseline_r2
    ]
})

metrics_path = (
    model_folder
    / "model_metrics.csv"
)

metrics.to_csv(
    metrics_path,
    index=False
)


# 17. SAVE PREDICTION RESULTS

prediction_path = (
    model_folder
    / "prediction_results.csv"
)

prediction_results.to_csv(
    prediction_path,
    index=False
)


# 18. FINAL COMPLETION MESSAGE

print("\n========================================")
print("MACHINE LEARNING PROCESS COMPLETED!")
print("========================================")

print("Selected Model:", best_model_name)
print("Model comparison saved:", comparison_path)
print("Model metrics saved:", metrics_path)
print("Predictions saved:", prediction_path)
print("Trained model saved:", model_path)

print("\nAll files saved successfully!")
