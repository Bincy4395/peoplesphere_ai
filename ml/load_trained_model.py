
import os
import mlflow
import mlflow.sklearn


# Step 1: Configure MLflow Tracking Server
mlflow.set_tracking_uri("http://127.0.0.1:5000")


# Step 2: Get MLflow Run ID from environment variable
run_id = os.getenv("MLFLOW_RUN_ID")

if not run_id:
    raise ValueError(
        "MLFLOW_RUN_ID environment variable is missing. "
        "Please configure your MLflow Run ID before running."
    )


# Step 3: Create model URI
model_uri = f"runs:/{run_id}/hr_classifier"


# Step 4: Load trained model
loaded_model = mlflow.sklearn.load_model(model_uri)

print("Model loaded successfully!")


# Step 5: Define new HR queries
questions = [
    "How can I apply for sick leave?",
    "Where can I download my salary slip?",
    "How do I check my attendance?",
    "What documents are needed for joining?"
]


# Step 6: Generate predictions
predictions = loaded_model.predict(questions)


# Step 7: Display predictions
print("\n========== MODEL PREDICTIONS ==========")

for question, prediction in zip(questions, predictions):

    print("\nQuestion:", question)
    print("Predicted Category:", prediction)
