
import pandas as pd
import re


# 1. Load dataset
df = pd.read_csv("ml/data/hr_queries.csv")


# 2. Text preprocessing function
def preprocess_text(text):

    # Convert to lowercase
    text = text.lower()

    # Remove leading and trailing spaces
    text = text.strip()

    # Remove punctuation
    text = re.sub(r"[^\w\s]", "", text)

    # Normalize multiple spaces
    text = " ".join(text.split())

    return text


# 3. Display original questions
print("\nOriginal Questions:")
print(df["query"].head())


# 4. Apply preprocessing
df["cleaned_query"] = df["query"].apply(preprocess_text)


# 5. Display cleaned questions
print("\nCleaned Questions:")
print(df[["query", "cleaned_query"]].head())


# 6. Display dataset shape
print("\nDataset Shape:")
print(df.shape)


# 7. Save preprocessed dataset
df.to_csv(
    "ml/data/hr_queries_cleaned.csv",
    index=False
)

print("\nPreprocessing completed successfully!")
