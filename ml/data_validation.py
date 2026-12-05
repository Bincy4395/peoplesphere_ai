
import pandas as pd
from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "data" / "hr_queries.csv"


# Allowed classification categories
ALLOWED_LABELS = {
    "LEAVE",
    "ATTENDANCE",
    "PAYROLL",
    "ONBOARDING",
    "OTHER"
}


def validate_dataset():

    print("\n========== DATA VALIDATION ==========")

    # 1. Load dataset
    df = pd.read_csv(DATASET_PATH)

    # 2. Required column validation
    required_columns = {"query", "label"}
    missing_columns = required_columns - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    print("\n1. Required columns: PASSED")

    # 3. Missing value validation
    missing_values = df[["query", "label"]].isnull().sum()

    print("\n2. Missing values:")
    print(missing_values)

    if missing_values.any():
        raise ValueError("Dataset contains missing values")

    # 4. Empty string validation
    empty_queries = (
        df["query"].astype(str).str.strip() == ""
    ).sum()

    empty_labels = (
        df["label"].astype(str).str.strip() == ""
    ).sum()

    print("\n3. Empty strings:")
    print("Empty queries:", empty_queries)
    print("Empty labels:", empty_labels)

    if empty_queries or empty_labels:
        raise ValueError("Dataset contains empty values")

    # 5. Duplicate validation
    duplicate_count = (
        df["query"]
        .astype(str)
        .str.strip()
        .str.lower()
        .duplicated()
        .sum()
    )

    print("\n4. Duplicate questions:", duplicate_count)

    if duplicate_count:
        raise ValueError("Dataset contains duplicate questions")

    # 6. Invalid label validation
    labels = set(
        df["label"]
        .astype(str)
        .str.strip()
        .str.upper()
        .unique()
    )

    invalid_labels = labels - ALLOWED_LABELS

    print("\n5. Invalid labels:", invalid_labels)

    if invalid_labels:
        raise ValueError(
            f"Invalid labels found: {invalid_labels}"
        )

    missing_labels = ALLOWED_LABELS - labels

    if missing_labels:
        raise ValueError(
            f"Missing categories: {missing_labels}"
        )

    # 7. Whitespace validation
    whitespace_count = (
        df["query"].astype(str)
        != df["query"].astype(str).str.strip()
    ).sum()

    print("\n6. Queries with outer whitespace:", whitespace_count)

    if whitespace_count:
        raise ValueError("Queries contain extra outer whitespace")

    # 8. Label distribution
    print("\n7. Label distribution:")
    print(df["label"].value_counts())

    print("\nTotal records:", len(df))
    print("\nDATA VALIDATION PASSED!")

    return df


# Standalone execution
if __name__ == "__main__":
    validate_dataset()
