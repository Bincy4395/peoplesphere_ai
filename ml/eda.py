
import pandas as pd
import matplotlib.pyplot as plt

from collections import Counter
from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parent

DATASET_PATH = BASE_DIR / "data" / "hr_queries_cleaned.csv"
REPORT_DIR = BASE_DIR / "reports" / "eda"


def run_eda():

    print("\n========== EXPLORATORY DATA ANALYSIS ==========")

    # Create report directory
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    # Load cleaned dataset
    df = pd.read_csv(DATASET_PATH)

    # Dataset overview
    print("\n========== DATASET OVERVIEW ==========")

    print("Total Records:", len(df))
    print("Total Columns:", len(df.columns))
    print("Dataset Shape:", df.shape)

    print("\nDataset Information:")
    df.info()

    # Class distribution
    print("\n========== CLASS DISTRIBUTION ==========")

    class_counts = df["label"].value_counts()

    print(class_counts)

    # Calculate word count
    df["word_count"] = (
        df["cleaned_query"]
        .fillna("")
        .astype(str)
        .str.split()
        .str.len()
    )

    print("\n========== TEXT LENGTH ANALYSIS ==========")

    print("Average Word Count:", df["word_count"].mean())
    print("Minimum Word Count:", df["word_count"].min())
    print("Maximum Word Count:", df["word_count"].max())

    # Category-wise word count
    print("\n========== CATEGORY-WISE ANALYSIS ==========")

    category_analysis = df.groupby("label")["word_count"].mean()

    print(category_analysis)

    # Word frequency
    print("\n========== WORD FREQUENCY ==========")

    all_words = " ".join(
        df["cleaned_query"].fillna("").astype(str)
    ).split()

    word_counts = Counter(all_words)

    print("Top 10 Most Common Words:")

    for word, count in word_counts.most_common(10):
        print(word, ":", count)

    # Visualization 1: Category distribution
    plt.figure(figsize=(8, 5))

    class_counts.plot(kind="bar")

    plt.title("HR Query Category Distribution")
    plt.xlabel("Category")
    plt.ylabel("Number of Questions")
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig(REPORT_DIR / "category_distribution.png")
    plt.close()

    # Visualization 2: Query length distribution
    plt.figure(figsize=(8, 5))

    df["word_count"].plot(kind="hist", bins=10)

    plt.title("HR Query Word Count Distribution")
    plt.xlabel("Number of Words")
    plt.ylabel("Number of Questions")
    plt.tight_layout()

    plt.savefig(REPORT_DIR / "query_length_distribution.png")
    plt.close()

    # Visualization 3: Category-wise word count
    plt.figure(figsize=(8, 5))

    category_analysis.plot(kind="bar")

    plt.title("Average Question Length by Category")
    plt.xlabel("Category")
    plt.ylabel("Average Word Count")
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig(REPORT_DIR / "category_word_count.png")
    plt.close()

    print("\nEDA reports saved to:", REPORT_DIR)

    print("\nEDA COMPLETED SUCCESSFULLY!")

    return {
        "total_records": len(df),
        "class_distribution": class_counts.to_dict(),
        "average_word_count": float(df["word_count"].mean()),
        "top_words": word_counts.most_common(10)
    }


# Standalone execution
if __name__ == "__main__":
    run_eda()
