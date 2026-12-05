
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

from ml.model_training import train_models


def evaluate_models(training_result=None):

    print("\n========== MODEL EVALUATION ==========")

    # Reuse existing training result when provided
    if training_result is None:
        training_result = train_models()

    trained_models = training_result["trained_models"]
    X_test = training_result["X_test"]
    y_test = training_result["y_test"]

    evaluation_results = {}

    for model_name, model in trained_models.items():

        print(f"\n========== {model_name} ==========")

        y_pred = model.predict(X_test)

        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(
            y_test, y_pred, average="weighted", zero_division=0
        )
        recall = recall_score(
            y_test, y_pred, average="weighted", zero_division=0
        )
        f1 = f1_score(
            y_test, y_pred, average="weighted", zero_division=0
        )

        print("Accuracy:", accuracy)
        print("Precision:", precision)
        print("Recall:", recall)
        print("F1 Score:", f1)

        print("\nClassification Report:")
        print(classification_report(y_test, y_pred, zero_division=0))

        print("\nConfusion Matrix:")
        print(confusion_matrix(y_test, y_pred))

        evaluation_results[model_name] = {
            "accuracy": accuracy,
            "precision": precision,
            "recall": recall,
            "f1_score": f1,
            "predictions": y_pred
        }

    return evaluation_results


if __name__ == "__main__":
    evaluate_models()
