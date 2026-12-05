
import pandas as pd

from sklearn.model_selection import (
    train_test_split,
    GridSearchCV
)

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    f1_score,
    classification_report
)


# Step 1: Load dataset
df = pd.read_csv("ml/data/hr_queries_cleaned.csv")

X = df["cleaned_query"]
y = df["label"]


# Step 2: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# Step 3: Create pipeline
pipeline = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])


# Step 4: Define hyperparameter grid
param_grid = {
    "tfidf__ngram_range": [(1, 1), (1, 2)],
    "classifier__C": [0.1, 1, 10]
}


# Step 5: Configure GridSearchCV
grid_search = GridSearchCV(
    estimator=pipeline,
    param_grid=param_grid,
    cv=5,
    scoring="f1_weighted",
    n_jobs=-1,
    verbose=1
)


# Step 6: Perform hyperparameter tuning
grid_search.fit(X_train, y_train)


# Step 7: Display best configuration
print("\n========== HYPERPARAMETER TUNING ==========")

print("Best Parameters:")
print(grid_search.best_params_)

print("\nBest Cross-Validation F1 Score:")
print(grid_search.best_score_)


# Step 8: Evaluate best model on test data
best_model = grid_search.best_estimator_

y_pred = best_model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

f1 = f1_score(
    y_test,
    y_pred,
    average="weighted",
    zero_division=0
)

print("\n========== BEST MODEL EVALUATION ==========")

print("Test Accuracy:", accuracy)
print("Test F1 Score:", f1)

print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    zero_division=0
))


# Step 9: Save search results
results_df = pd.DataFrame(grid_search.cv_results_)

results_df.to_csv(
    "ml/data/hyperparameter_results.csv",
    index=False
)

print("\nHyperparameter results saved successfully!")
