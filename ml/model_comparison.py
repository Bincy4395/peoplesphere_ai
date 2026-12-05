
from pathlib import Path

import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

from ml.model_training import train_models


BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "reports" / "model_comparison"


def compare_models(training_result=None):

    print("\n========== MODEL COMPARISON ==========")

    if training_result is None:
        training_result = train_models()

    trained_models = training_result["trained_models"]
    X_test = training_result["X_test"]
    y_test = training_result["y_test"]

    results = []

    for model_name, model in trained_models.items():

        y_pred = model.predict(X_test)

        results.append({
            "Model": model_name,
            "Accuracy": accuracy_score(y_test, y_pred),
            "Precision": precision_score(
                y_test, y_pred,
                average="weighted",
                zero_division=0
            ),
            "Recall": recall_score(
                y_test, y_pred,
                average="weighted",
                zero_division=0
            ),
            "F1 Score": f1_score(
                y_test, y_pred,
                average="weighted",
                zero_division=0
            )
        })

    results_df = pd.DataFrame(results)

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    output_path = REPORT_DIR / "model_comparison_results.csv"
    results_df.to_csv(output_path, index=False)

    print(results_df.to_string(index=False))
    print("\nComparison results saved to:", output_path)

    return results_df


if __name__ == "__main__":
    compare_models()
