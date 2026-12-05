
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter


# 1. Load cleaned dataset
df = pd.read_csv("ml/data/hr_queries_cleaned.csv")


# 2. Dataset overview
print("\n========== DATASET OVERVIEW ==========")

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Dataset Shape:", df.shape)

print("\nDataset Information:")
df.info()


# 3. Class distribution
print("\n========== CLASS DISTRIBUTION ==========")

class_counts = df["label"].value_counts()

print(class_counts)


# 4. Calculate word count
df["word_count"] = (
    df["cleaned_query"].fillna("").astype(str).str.split().str.len()
)

print("\n========== TEXT LENGTH ANALYSIS ==========")

print("Average Word Count:", df["word_count"].mean())
print("Minimum Word Count:", df["word_count"].min())
print("Maximum Word Count:", df["word_count"].max())


# 5. Category-wise average word count
print("\n========== CATEGORY-WISE ANALYSIS ==========")

category_analysis = df.groupby("label")["word_count"].mean()

print(category_analysis)


# 6. Most common words
print("\n========== WORD FREQUENCY ==========")

all_words = " ".join(
    df["cleaned_query"].fillna("").astype(str)
).split()

word_counts = Counter(all_words)

print("Top 10 Most Common Words:")

for word, count in word_counts.most_common(10):
    print(word, ":", count)


# 7. Plot category distribution
plt.figure(figsize=(8, 5))

class_counts.plot(kind="bar")

plt.title("HR Query Category Distribution")
plt.xlabel("Category")
plt.ylabel("Number of Questions")
plt.xticks(rotation=30)
plt.tight_layout()

plt.show()


# 8. Plot question length distribution
plt.figure(figsize=(8, 5))

df["word_count"].plot(kind="hist", bins=10)

plt.title("HR Query Word Count Distribution")
plt.xlabel("Number of Words")
plt.ylabel("Number of Questions")
plt.tight_layout()

plt.show()


# 9. Plot category-wise average word count
plt.figure(figsize=(8, 5))

category_analysis.plot(kind="bar")

plt.title("Average Question Length by Category")
plt.xlabel("Category")
plt.ylabel("Average Word Count")
plt.xticks(rotation=30)
plt.tight_layout()

plt.show()


print("\nEDA COMPLETED SUCCESSFULLY!")
