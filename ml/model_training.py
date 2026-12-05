import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# 1. Load dataset
df = pd.read_csv("ml/data/hr_queries_cleaned.csv")

X = df["cleaned_query"]
y = df["label"]

# 2. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 3. Create ML pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

# 4. Train model
model.fit(X_train, y_train)

# 5. Display training information
print("\n========== MODEL TRAINING ==========")

print("Training completed successfully!")

print("\nTraining Records:", len(X_train))
print("Testing Records:", len(X_test))

print("\nModel:", model.named_steps["classifier"])

print("\nClasses Learned:")
print(model.classes_)

# 6. Test sample predictions
sample_questions = [
    "How can I apply for sick leave?",
    "Where can I download my salary slip?",
    "How do I check my attendance?"
]

predictions = model.predict(sample_questions)

print("\n========== SAMPLE PREDICTIONS ==========")

for question, prediction in zip(sample_questions, predictions):
    print(f"\nQuestion: {question}")
    print(f"Predicted Category: {prediction}")