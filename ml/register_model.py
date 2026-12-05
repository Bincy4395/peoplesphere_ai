
import os
import mlflow
from mlflow import MlflowClient


# Step 1: Configure MLflow Tracking Server
mlflow.set_tracking_uri("http://127.0.0.1:5000")

client = MlflowClient()


# Step 2: Get MLflow Run ID from environment variable
run_id = os.getenv("MLFLOW_RUN_ID")

if not run_id:
    raise ValueError(
        "MLFLOW_RUN_ID environment variable is missing. "
        "Please configure your MLflow Run ID before registering."
    )


# Step 3: Create model artifact URI
model_uri = f"runs:/{run_id}/hr_classifier"


# Step 4: Register the model
registered_model = mlflow.register_model(
    model_uri=model_uri,
    name="PeopleSphere_HR_Classifier"
)


# Step 5: Display registration details
print("\nModel registered successfully!")
print("Model Name:", registered_model.name)
print("Model Version:", registered_model.version)
