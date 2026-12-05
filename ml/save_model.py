
import pandas as pd
import joblib

from pathlib import Path
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from ml.config import (
    DATASET_PATH,
    MODEL_C,
    MAX_ITER,
    NGRAM_RANGE
)

# 1. Load the cleaned dataset
df = pd.read_csv(DATASET_PATH)

X = df["cleaned_query"]
y = df["label"]

# 2. Create complete ML pipeline
model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(ngram_range=NGRAM_RANGE)
    ),
    (
        "classifier",
        LogisticRegression(
            C=MODEL_C,
            max_iter=MAX_ITER
        )
    )
])

# 3. Train final model using the full dataset
model.fit(X, y)

# 4. Create models directory
model_dir = Path("ml/models")
model_dir.mkdir(parents=True, exist_ok=True)

# 5. Save the complete pipeline
model_path = model_dir / "hr_classifier.joblib"

joblib.dump(model, model_path)

print("Model saved successfully!")
print("Model location:", model_path)
print("Training records:", len(df))
