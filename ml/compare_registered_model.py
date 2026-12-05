
from pathlib import Path

import joblib
import mlflow
import mlflow.sklearn

from mlflow import MlflowClient


# ==========================================
# CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

LOCAL_MODEL_PATH = BASE_DIR / "models" / "hr_classifier.joblib"

TRACKING_URI = "http://127.0.0.1:5000"

REGISTERED_MODEL_NAME = "PeopleSphere_HR_Classifier"

MODEL_VERSION = "2"


# ==========================================
# LOAD MODEL FROM REGISTRY
# ==========================================

def load_registered_model():

    print("\n========== LOAD REGISTERED MODEL ==========")

    mlflow.set_tracking_uri(TRACKING_URI)

    client = MlflowClient(
        tracking_uri=TRACKING_URI
    )

    # Get model version details
    model_version = client.get_model_version(
        name=REGISTERED_MODEL_NAME,
        version=MODEL_VERSION
    )

    print("Model Name:", REGISTERED_MODEL_NAME)
    print("Model Version:", model_version.version)
    print("Model Status:", model_version.status)

    if model_version.status != "READY":
        raise RuntimeError(
            f"Model is not ready: {model_version.status}"
        )

    # Registry model URI
    model_uri = (
        f"models:/{REGISTERED_MODEL_NAME}/{MODEL_VERSION}"
    )

    print("\nLoading model from:", model_uri)

    registered_model = mlflow.sklearn.load_model(
        model_uri
    )

    print("Registered model loaded successfully!")

    return registered_model


# ==========================================
# LOAD LOCAL MODEL
# ==========================================

def load_local_model():

    print("\n========== LOAD LOCAL MODEL ==========")

    if not LOCAL_MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Local model not found: {LOCAL_MODEL_PATH}"
        )

    local_model = joblib.load(LOCAL_MODEL_PATH)

    print("Local model loaded successfully!")

    return local_model


# ==========================================
# COMPARE MODEL PREDICTIONS
# ==========================================

def compare_predictions():

    print("\n========== MODEL COMPARISON ==========")

    registered_model = load_registered_model()

    local_model = load_local_model()

    test_queries = [
        "I want to apply for annual leave",
        "My attendance is not updated",
        "I need my salary slip",
        "How do I complete employee onboarding?",
        "Where can I find the employee handbook"
    ]

    registered_predictions = registered_model.predict(
        test_queries
    )

    local_predictions = local_model.predict(
        test_queries
    )

    print("\nPrediction Comparison:\n")

    for query, registry_pred, local_pred in zip(
        test_queries,
        registered_predictions,
        local_predictions
    ):

        print("Query:", query)

        print("Registry Prediction:", registry_pred)

        print("Local Prediction:", local_pred)

        print(
            "Match:",
            registry_pred == local_pred
        )

        print("-" * 50)

    # Check whether both models produce identical predictions
    if (registered_predictions == local_predictions).all():

        print("\nSUCCESS: Both models produce identical predictions!")

    else:

        print("\nWARNING: Model predictions are different!")


# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":

    compare_predictions()
