
from pathlib import Path

import pandas as pd

from sklearn.model_selection import GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


BASE_DIR = Path(__file__).resolve().parent
SPLIT_DIR = BASE_DIR / "reports" / "data_split"
REPORT_DIR = BASE_DIR / "reports" / "hyperparameter_tuning"


def tune_models(training_data=None):

    print("\n========== HYPERPARAMETER TUNING ==========")

    # 1. Get training and testing data
    if training_data is None:

        train_df = pd.read_csv(SPLIT_DIR / "train.csv")
        test_df = pd.read_csv(SPLIT_DIR / "test.csv")

        X_train = train_df["query"]
        y_train = train_df["label"]

        X_test = test_df["query"]
        y_test = test_df["label"]

    else:

        X_train = training_data["X_train"]
        y_train = training_data["y_train"]
        X_test = training_data["X_test"]
        y_test = training_data["y_test"]

    print("Training Records:", len(X_train))
    print("Testing Records:", len(X_test))

    # 2. Define model configurations
    model_configs = {
        "Logistic Regression": {
            "classifier": LogisticRegression(max_iter=1000),
            "params": {
                "tfidf__ngram_range": [(1, 1), (1, 2)],
                "classifier__C": [0.1, 1, 10]
            }
        },

        "Naive Bayes": {
            "classifier": MultinomialNB(),
            "params": {
                "tfidf__ngram_range": [(1, 1), (1, 2)],
                "classifier__alpha": [0.1, 0.5, 1.0]
            }
        },

        "Linear SVC": {
            "classifier": LinearSVC(),
            "params": {
                "tfidf__ngram_range": [(1, 1), (1, 2)],
                "classifier__C": [0.1, 1, 10]
            }
        }
    }

    tuning_results = []
    best_models = {}

    # 3. Tune each model
    for model_name, config in model_configs.items():

        print(f"\n========== {model_name} ==========")

        pipeline = Pipeline([
            ("tfidf", TfidfVectorizer()),
            ("classifier", config["classifier"])
        ])

        grid_search = GridSearchCV(
            estimator=pipeline,
            param_grid=config["params"],
            cv=5,
            scoring="f1_weighted",
            n_jobs=-1,
            verbose=1
        )

        grid_search.fit(X_train, y_train)

        best_model = grid_search.best_estimator_
        best_models[model_name] = best_model

        # 4. Evaluate on test data
        y_pred = best_model.predict(X_test)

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

        tuning_results.append({
            "Model": model_name,
            "Best Parameters": str(grid_search.best_params_),
            "CV F1 Score": grid_search.best_score_,
            "Test Accuracy": accuracy,
            "Test Precision": precision,
            "Test Recall": recall,
            "Test F1 Score": f1
        })

        print("\nBest Parameters:")
        print(grid_search.best_params_)

        print("\nBest CV F1 Score:", round(grid_search.best_score_, 4))
        print("Test Accuracy:", round(accuracy, 4))
        print("Test F1 Score:", round(f1, 4))

    # 5. Prepare comparison results
    results_df = pd.DataFrame(tuning_results)

    results_df = results_df.sort_values(
        by="CV F1 Score",
        ascending=False
    ).reset_index(drop=True)

    print("\n========== TUNING COMPARISON ==========")
    print(results_df.to_string(index=False))

    # 6. Save results
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    output_path = REPORT_DIR / "hyperparameter_results.csv"
    results_df.to_csv(output_path, index=False)

    print("\nTuning results saved:", output_path)

    return best_models, results_df


if __name__ == "__main__":
    tune_models()
