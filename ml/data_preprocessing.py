
import pandas as pd
import re
from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parent
RAW_DATA_PATH = BASE_DIR / "data" / "hr_queries.csv"
CLEANED_DATA_PATH = BASE_DIR / "data" / "hr_queries_cleaned.csv"


def preprocess_text(text: str) -> str:
    """
    Clean an individual HR query.
    """

    text = text.lower()
    text = text.strip()
    text = re.sub(r"[^\w\s]", "", text)
    text = " ".join(text.split())

    return text


def preprocess_dataset():
    """
    Load raw dataset, preprocess queries,
    and save the cleaned dataset.
    """

    print("\n========== DATA PREPROCESSING ==========")

    # Load original dataset
    df = pd.read_csv(RAW_DATA_PATH)

    # Validate required columns before processing
    required_columns = {"query", "label"}

    if not required_columns.issubset(df.columns):
        raise ValueError("Dataset must contain query and label columns")

    # Clean query text
    df["cleaned_query"] = df["query"].apply(preprocess_text)

    # Save cleaned dataset
    df.to_csv(CLEANED_DATA_PATH, index=False)

    print("Preprocessing completed successfully!")
    print("Total records:", len(df))
    print("Dataset shape:", df.shape)
    print("Saved to:", CLEANED_DATA_PATH)

    return df


# Standalone execution
if __name__ == "__main__":
    preprocess_dataset()
