
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

REPORT_DIR = BASE_DIR / "reports" / "model_selection"


def select_best_model(best_models, tuning_results):

    print("\n========== MODEL SELECTION ==========")

    # 1. Sort tuning results by CV F1 Score
    tuning_df = tuning_results.sort_values(
        by="CV F1 Score",
        ascending=False
    ).reset_index(drop=True)

    print("\n========== TUNED MODEL COMPARISON ==========")
    print(tuning_df.to_string(index=False))

    # 2. Select the best candidate
    best_row = tuning_df.iloc[0]

    selected_model_name = best_row["Model"]

    # 3. Retrieve the actual tuned model object
    selected_model = best_models[selected_model_name]

    print("\n========== SELECTED MODEL ==========")

    print("Model:", selected_model_name)
    print("Best CV F1 Score:", best_row["CV F1 Score"])
    print("Test Accuracy:", best_row["Test Accuracy"])
    print("Test F1 Score:", best_row["Test F1 Score"])
    print("Best Parameters:", best_row["Best Parameters"])

    # 4. Create selection report
    selection = pd.DataFrame([{
        "Selected Model": selected_model_name,
        "CV F1 Score": best_row["CV F1 Score"],
        "Test Accuracy": best_row["Test Accuracy"],
        "Test Precision": best_row["Test Precision"],
        "Test Recall": best_row["Test Recall"],
        "Test F1 Score": best_row["Test F1 Score"],
        "Best Parameters": best_row["Best Parameters"]
    }])

    # 5. Save selection report
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    output_path = REPORT_DIR / "model_selection_summary.csv"
    selection.to_csv(output_path, index=False)

    print("\nModel selection summary saved:", output_path)

    # 6. Return both model name and actual model object
    return {
        "model_name": selected_model_name,
        "model": selected_model,
        "metrics": best_row.to_dict()
    }


if __name__ == "__main__":

    from ml.hyperparameter_tuning import tune_models

    best_models, tuning_results = tune_models()

    select_best_model(best_models, tuning_results)
