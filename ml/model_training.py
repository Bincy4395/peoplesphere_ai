
from pathlib import Path

import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC


BASE_DIR = Path(__file__).resolve().parent
SPLIT_DIR = BASE_DIR / "reports" / "data_split"


def train_models():

    print("\n========== MODEL TRAINING ==========")

    # 1. Load train and test datasets
    train_df = pd.read_csv(SPLIT_DIR / "train.csv")
    test_df = pd.read_csv(SPLIT_DIR / "test.csv")

    X_train = train_df["query"]
    y_train = train_df["label"]

    X_test = test_df["query"]
    y_test = test_df["label"]

    print("Training Records:", len(X_train))
    print("Testing Records:", len(X_test))

    # 2. Define classifiers
    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000),
        "Naive Bayes": MultinomialNB(),
        "Linear SVC": LinearSVC()
    }

    trained_models = {}

    # 3. Train all models
    for model_name, classifier in models.items():

        pipeline = Pipeline([
            ("tfidf", TfidfVectorizer()),
            ("classifier", classifier)
        ])

        pipeline.fit(X_train, y_train)

        trained_models[model_name] = pipeline

        print(f"{model_name} trained successfully!")

    print("\nAll models trained successfully!")

    # 4. Return trained models and test data
    return {
        "trained_models": trained_models,
        "X_train": X_train,
        "y_train": y_train,
        "X_test": X_test,
        "y_test": y_test
    }

if __name__ == "__main__":
    train_models()
