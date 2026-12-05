
import pandas as pd

from sklearn.model_selection import train_test_split


# 1. Load preprocessed dataset
df = pd.read_csv("ml/data/hr_queries_cleaned.csv")


# 2. Define features (X) and target (y)
X = df["cleaned_query"]
y = df["label"]


# 3. Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# 4. Display dataset sizes
print("\n========== DATASET SPLIT ==========")

print("Original Dataset:", len(df))

print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))


# 5. Display training category distribution
print("\n========== TRAINING DISTRIBUTION ==========")

print(y_train.value_counts())


# 6. Display testing category distribution
print("\n========== TESTING DISTRIBUTION ==========")

print(y_test.value_counts())


# 7. Display sample training records
print("\n========== TRAINING SAMPLES ==========")

print(X_train.head())


# 8. Display sample testing records
print("\n========== TESTING SAMPLES ==========")

print(X_test.head())
