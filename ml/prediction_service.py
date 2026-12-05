
import mlflow
import mlflow.sklearn

from mlflow import MlflowClient

from ml.config import (
    MLFLOW_TRACKING_URI,
    REGISTERED_MODEL_NAME,
    MODEL_VERSION
)


class HRPredictionService:

    def __init__(self):

        print("\n========== HR PREDICTION SERVICE ==========")

        # 1. Configure MLflow
        mlflow.set_tracking_uri(MLFLOW_TRACKING_URI)

        # 2. Verify registered model
        client = MlflowClient(
            tracking_uri=MLFLOW_TRACKING_URI
        )

        model_version = client.get_model_version(
            name=REGISTERED_MODEL_NAME,
            version=MODEL_VERSION
        )

        if model_version.status != "READY":
            raise RuntimeError(
                f"Model is not ready: {model_version.status}"
            )

        # 3. Load model from MLflow Registry
        model_uri = (
            f"models:/{REGISTERED_MODEL_NAME}/{MODEL_VERSION}"
        )

        self.model = mlflow.sklearn.load_model(
            model_uri
        )

        print("HR Prediction Service initialized!")
        print("Registered Model:", REGISTERED_MODEL_NAME)
        print("Model Version:", MODEL_VERSION)

    # 4. Predict HR query
    def predict(self, query: str) -> str:

        if not query or not query.strip():
            raise ValueError("HR query cannot be empty")

        prediction = self.model.predict([query])[0]

        return prediction


# Initialize prediction service
hr_service = HRPredictionService()
