
import pandas as pd

# Step 1: Load model comparison results
comparison_df = pd.read_csv(
    "ml/data/model_comparison_results.csv"
)

# Step 2: Load hyperparameter tuning results
tuning_df = pd.read_csv(
    "ml/data/hyperparameter_results.csv"
)

# Step 3: Display model comparison
print("\n========== MODEL COMPARISON ==========")

print(comparison_df.to_string(index=False))

# Step 4: Display best hyperparameter configuration
best_tuning = tuning_df.sort_values(
    by="mean_test_score",
    ascending=False
).iloc[0]

print("\n========== BEST HYPERPARAMETERS ==========")

print("Best CV F1 Score:", best_tuning["mean_test_score"])

print("Best Parameters:")
print(best_tuning["params"])

# Step 5: Identify the best candidate from comparison
best_model = comparison_df.sort_values(
    by="F1 Score",
    ascending=False
).iloc[0]

print("\n========== SELECTED CANDIDATE ==========")

print("Model:", best_model["Model"])
print("Accuracy:", best_model["Accuracy"])
print("F1 Score:", best_model["F1 Score"])

# Step 6: Save selection summary
selection = pd.DataFrame([{
    "Selected Model": best_model["Model"],
    "Accuracy": best_model["Accuracy"],
    "F1 Score": best_model["F1 Score"],
    "Best CV F1 Score": best_tuning["mean_test_score"],
    "Best Parameters": str(best_tuning["params"])
}])

selection.to_csv(
    "ml/data/model_selection_summary.csv",
    index=False
)

print("\nModel selection summary saved successfully!")
