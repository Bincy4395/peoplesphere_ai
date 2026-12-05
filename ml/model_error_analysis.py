
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

from ml.model_training import train_models


BASE_DIR = Path(__file__).resolve().parent

REPORT_DIR = BASE_DIR / "reports" / "error_analysis"
ERROR_DIR = BASE_DIR / "data" / "model_errors"


def analyze_model_errors(training_result=None):

    print("\n========== MODEL ERROR ANALYSIS ==========")

    # Reuse existing trained models
    if training_result is None:
        training_result = train_models()

    trained_models = training_result["trained_models"]
    X_test = training_result["X_test"]
    y_test = training_result["y_test"]

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    ERROR_DIR.mkdir(parents=True, exist_ok=True)

    for model_name, model in trained_models.items():

        print(f"\n========== {model_name} ==========")

        y_pred = model.predict(X_test)

        # Identify incorrect predictions
        error_df = pd.DataFrame({
            "query": X_test.values,
            "actual": y_test.values,
            "predicted": y_pred
        })

        errors = error_df[
            error_df["actual"] != error_df["predicted"]
        ]

        print("Total Errors:", len(errors))

        if not errors.empty:
            print(errors.to_string(index=False))

        # Save error CSV
        file_name = model_name.lower().replace(" ", "_")

        errors.to_csv(
            ERROR_DIR / f"{file_name}_errors.csv",
            index=False
        )

        # Generate confusion matrix
        cm = confusion_matrix(
            y_test,
            y_pred,
            labels=model.classes_
        )

        display = ConfusionMatrixDisplay(
            confusion_matrix=cm,
            display_labels=model.classes_
        )

        display.plot(
            cmap="Blues",
            xticks_rotation=45
        )

        plt.title(f"{model_name} - Confusion Matrix")
        plt.tight_layout()

        plt.savefig(
            REPORT_DIR / f"{file_name}_confusion_matrix.png"
        )

        plt.close()

        print("Error CSV and confusion matrix saved.")

    print("\nError analysis completed successfully!")


if __name__ == "__main__":
    analyze_model_errors()
