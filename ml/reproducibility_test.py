
import pandas as pd

from sklearn.model_selection import train_test_split

from ml.config import (
    DATASET_PATH,
    TEST_SIZE,
    RANDOM_STATE
)

# Load dataset
df = pd.read_csv(DATASET_PATH)

X = df["cleaned_query"]
y = df["label"]

# First split
X_train_1, X_test_1, y_train_1, y_test_1 = train_test_split(
    X,
    y,
    test_size=TEST_SIZE,
    random_state=RANDOM_STATE,
    stratify=y
)

# Second split
X_train_2, X_test_2, y_train_2, y_test_2 = train_test_split(
    X,
    y,
    test_size=TEST_SIZE,
    random_state=RANDOM_STATE,
    stratify=y
)

# Compare results
print("Training data identical:",
      X_train_1.equals(X_train_2))

print("Testing data identical:",
      X_test_1.equals(X_test_2))

print("Training labels identical:",
      y_train_1.equals(y_train_2))

print("Testing labels identical:",
      y_test_1.equals(y_test_2))
