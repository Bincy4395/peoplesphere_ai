
import pandas as pd

# 1. Load dataset
df = pd.read_csv("ml/data/hr_queries.csv")

print("DATA VALIDATION STARTED")

# 2. Define allowed labels
allowed_labels = {
    "LEAVE",
    "ATTENDANCE",
    "PAYROLL",
    "ONBOARDING",
    "OTHER"
}

# 3. Check required columns
required_columns = {"query", "label"}

missing_columns = required_columns - set(df.columns)

print("\n1. Required Column Validation:")
if missing_columns:
    print("Missing columns:", missing_columns)
else:
    print("All required columns are available.")

# 4. Check missing values
print("\n2. Missing Value Validation:")
print(df[["query", "label"]].isnull().sum())

# 5. Check empty strings
print("\n3. Empty String Validation:")

empty_queries = (
    df["query"].fillna("").astype(str).str.strip() == ""
).sum()

empty_labels = (
    df["label"].fillna("").astype(str).str.strip() == ""
).sum()

print("Empty queries:", empty_queries)
print("Empty labels:", empty_labels)

# 6. Check duplicate questions
print("\n4. Duplicate Validation:")

duplicate_count = (
    df["query"].dropna().astype(str).str.strip().str.lower().duplicated()
).sum()

print("Duplicate questions:", duplicate_count)

# 7. Check invalid labels
print("\n5. Invalid Label Validation:")

labels = set(
    df["label"].dropna().astype(str).str.strip().str.upper().unique()
)

invalid_labels = labels - allowed_labels

if invalid_labels:
    print("Invalid labels:", invalid_labels)
else:
    print("All labels are valid.")

# 8. Check whitespace
print("\n6. Whitespace Validation:")

whitespace_count = (
    df["query"].fillna("").astype(str) !=
    df["query"].fillna("").astype(str).str.strip()
).sum()

print("Queries with extra outer spaces:", whitespace_count)

# 9. Label distribution
print("\n7. Label Distribution:")
print(df["label"].value_counts())

# 10. Final validation summary
print("\nDATA VALIDATION COMPLETED")
