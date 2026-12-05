
import pandas as pd

from pathlib import Path
from sklearn.model_selection import train_test_split

from ml.config import TEST_SIZE, RANDOM_STATE


# Project paths
BASE_DIR = Path(__file__).resolve().parent

DATASET_PATH = BASE_DIR / "data" / "hr_queries_cleaned.csv"
REPORT_DIR = BASE_DIR / "reports" / "data_split"


def create_train_test_split():

    print("\n========== TRAIN TEST SPLIT ==========")

    # Load cleaned dataset
    df = pd.read_csv(DATASET_PATH)

    # Features and target
    X = df["cleaned_query"]
    y = df["label"]

    # Stratified train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=y
    )

    print("\nOriginal Dataset:", len(df))
    print("Training Records:", len(X_train))
    print("Testing Records:", len(X_test))

    print("\n========== TRAINING DISTRIBUTION ==========")
    print(y_train.value_counts())

    print("\n========== TESTING DISTRIBUTION ==========")
    print(y_test.value_counts())

    # Save split datasets
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    train_df = pd.DataFrame({
        "query": X_train,
        "label": y_train
    })

    test_df = pd.DataFrame({
        "query": X_test,
        "label": y_test
    })

    train_df.to_csv(REPORT_DIR / "train.csv", index=False)
    test_df.to_csv(REPORT_DIR / "test.csv", index=False)

    print("\nTrain and test datasets saved successfully!")

    return X_train, X_test, y_train, y_test


# Standalone execution
if __name__ == "__main__":
    create_train_test_split()
