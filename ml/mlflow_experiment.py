
import pandas as pd
import mlflow

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    ConfusionMatrixDisplay
)

import matplotlib.pyplot as plt


# Step 1: Configure MLflow
mlflow.set_tracking_uri("http://127.0.0.1:5000")

mlflow.set_experiment("PeopleSphere_HR_Classification")


# Step 2: Load dataset
df = pd.read_csv("ml/data/hr_queries_cleaned.csv")

X = df["cleaned_query"]
y = df["label"]


# Step 3: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# Step 4: Define model configuration
C = 10
max_iter = 1000

model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 1))),
    ("classifier", LogisticRegression(
        C=C,
        max_iter=max_iter
    ))
])


# Step 5: Start MLflow run
with mlflow.start_run(run_name="Logistic_Regression"):

    # Log parameters
    mlflow.log_param("algorithm", "Logistic Regression")
    mlflow.log_param("C", C)
    mlflow.log_param("max_iter", max_iter)
    mlflow.log_param("ngram_range", "(1, 1)")
    mlflow.log_param("test_size", 0.2)
    mlflow.log_param("random_state", 42)

    # Train model
    model.fit(X_train, y_train)

    # Predict
    y_pred = model.predict(X_test)

    # Calculate metrics
    accuracy = accuracy_score(y_test, y_pred)

    precision = precision_score(
        y_test, y_pred,
        average="weighted",
        zero_division=0
    )

    recall = recall_score(
        y_test, y_pred,
        average="weighted",
        zero_division=0
    )

    f1 = f1_score(
        y_test, y_pred,
        average="weighted",
        zero_division=0
    )

    # Log metrics
    mlflow.log_metric("accuracy", accuracy)
    mlflow.log_metric("precision", precision)
    mlflow.log_metric("recall", recall)
    mlflow.log_metric("f1_score", f1)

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

    display.plot(cmap="Blues", xticks_rotation=45)

    plt.title("HR Classification Confusion Matrix")
    plt.tight_layout()

    # Save artifact
    artifact_path = "ml/confusion_matrix_mlflow.png"
    plt.savefig(artifact_path)
    plt.close()

    # Log artifact
    mlflow.log_artifact(artifact_path)


    # Step 10: Log trained model
    mlflow.sklearn.log_model(
        sk_model=model,
        artifact_path="hr_classifier"
    )

    print("\nTrained model logged successfully!")


    print("\n========== MLFLOW EXPERIMENT ==========")

    print("Experiment: PeopleSphere_HR_Classification")
    print("Accuracy:", accuracy)
    print("Precision:", precision)
    print("Recall:", recall)
    print("F1 Score:", f1)

    print("\nMLflow Run ID:", mlflow.active_run().info.run_id)

    print("\nExperiment logged successfully!")
