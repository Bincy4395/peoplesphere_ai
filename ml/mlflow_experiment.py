
from pathlib import Path

import mlflow
import mlflow.sklearn
from mlflow import MlflowClient

import matplotlib.pyplot as plt

from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay


# ==================================================
# CONFIGURATION
# ==================================================

BASE_DIR = Path(__file__).resolve().parent

ARTIFACT_DIR = BASE_DIR / "reports" / "mlflow"

TRACKING_URI = "http://127.0.0.1:5000"

EXPERIMENT_NAME = "PeopleSphere_HR_Classification"

REGISTERED_MODEL_NAME = "PeopleSphere_HR_Classifier"


# ==================================================
# MLFLOW EXPERIMENT TRACKING
# ==================================================

def log_selected_model(selection_result, training_result):

    print("\n========== MLFLOW EXPERIMENT TRACKING ==========")

    # 1. Configure MLflow
    mlflow.set_tracking_uri(TRACKING_URI)

    mlflow.set_experiment(EXPERIMENT_NAME)

    # Close any previously active run
    if mlflow.active_run():
        mlflow.end_run()

    # 2. Get selected model and test data
    model_name = selection_result["model_name"]

    model = selection_result["model"]

    metrics = selection_result["metrics"]

    X_train = training_result["X_train"]

    X_test = training_result["X_test"]

    y_test = training_result["y_test"]

    total_records = len(X_train) + len(X_test)

    # 3. Generate predictions
    y_pred = model.predict(X_test)

    # 4. Start a NEW MLflow run
    with mlflow.start_run(
        run_name=f"{model_name}_Automated"
    ):

        # Log model information
        mlflow.log_params({
            "algorithm": model_name,
            "dataset_records": total_records,
            "training_records": len(X_train),
            "testing_records": len(X_test)
        })

        # Log classifier parameters
        classifier_params = (
            model.named_steps["classifier"].get_params()
        )

        mlflow.log_params({
            f"classifier_{key}": value
            for key, value in classifier_params.items()
            if value is not None
            and isinstance(value, (str, int, float, bool))
        })

        # Log TF-IDF parameters
        tfidf_params = model.named_steps["tfidf"].get_params()

        mlflow.log_param(
            "tfidf_ngram_range",
            str(tfidf_params["ngram_range"])
        )

        # 5. Log performance metrics
        mlflow.log_metrics({
            "cv_f1_score": float(metrics["CV F1 Score"]),
            "test_accuracy": float(metrics["Test Accuracy"]),
            "test_precision": float(metrics["Test Precision"]),
            "test_recall": float(metrics["Test Recall"]),
            "test_f1_score": float(metrics["Test F1 Score"])
        })

        # 6. Generate confusion matrix
        ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)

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

        confusion_matrix_path = (
            ARTIFACT_DIR / "confusion_matrix_mlflow.png"
        )

        plt.savefig(confusion_matrix_path)

        plt.close()

        # 7. Log confusion matrix artifact
        mlflow.log_artifact(
            str(confusion_matrix_path)
        )

        # 8. Log selected trained model
        mlflow.sklearn.log_model(
            sk_model=model,
            name="hr_classifier"
        )

        # Capture run ID
        run_id = mlflow.active_run().info.run_id

        print("\nSelected Model:", model_name)

        print("MLflow Experiment:", EXPERIMENT_NAME)

        print("Dataset Records:", total_records)

        print("CV F1 Score:", metrics["CV F1 Score"])

        print("Test Accuracy:", metrics["Test Accuracy"])

        print("Test F1 Score:", metrics["Test F1 Score"])

        print("MLflow Run ID:", run_id)

    print("\nMLflow logging completed successfully!")

    # ==================================================
    # 9. REGISTER SELECTED MODEL
    # ==================================================

    print("\n========== MLFLOW MODEL REGISTRY ==========")

    model_uri = f"runs:/{run_id}/hr_classifier"

    registered_model = mlflow.register_model(
        model_uri=model_uri,
        name=REGISTERED_MODEL_NAME,
        await_registration_for=300
    )

    print("\nModel registered successfully!")

    print("Registered Model:", REGISTERED_MODEL_NAME)

    print("Model Version:", registered_model.version)

    print("Model Status:", registered_model.status)

    # Verify registration
    client = MlflowClient(
        tracking_uri=TRACKING_URI
    )

    model_version = client.get_model_version(
        name=REGISTERED_MODEL_NAME,
        version=registered_model.version
    )

    print("Model Source:", model_version.source)

    print("Source Run ID:", model_version.run_id)

    print("\n========== MLFLOW COMPLETED ==========")

    return run_id
