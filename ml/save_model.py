
import joblib

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "models"
MODEL_PATH = MODEL_DIR / "hr_classifier.joblib"


def save_selected_model(selection_result):

    print("\n========== MODEL SAVING ==========")

    # 1. Get selected model details
    model_name = selection_result["model_name"]
    model = selection_result["model"]
    metrics = selection_result["metrics"]

    # 2. Create models directory
    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    # 3. Save selected complete pipeline
    joblib.dump(model, MODEL_PATH)

    print("\nSelected Model:", model_name)
    print("Model saved successfully!")
    print("Model location:", MODEL_PATH)

    print("\nModel Performance:")
    print("CV F1 Score:", metrics["CV F1 Score"])
    print("Test Accuracy:", metrics["Test Accuracy"])
    print("Test F1 Score:", metrics["Test F1 Score"])

    return MODEL_PATH


if __name__ == "__main__":

    from ml.hyperparameter_tuning import tune_models
    from ml.model_selection import select_best_model

    best_models, tuning_results = tune_models()

    selection_result = select_best_model(
        best_models,
        tuning_results
    )

    save_selected_model(selection_result)
