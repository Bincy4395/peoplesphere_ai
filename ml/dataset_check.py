import pandas as pd

# Step 1: Load dataset
df = pd.read_csv("ml/data/hr_queries.csv")

# Step 2: Display first 5 records
print("\nFirst 5 Records:")
print(df.head())

# Step 3: Dataset information
print("\nDataset Information:")
df.info()

# Step 4: Total records
print("\nTotal Records:")
print(len(df))

# Step 5: Category distribution
print("\nCategory Distribution:")
print(df["label"].value_counts())

# Step 6: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 7: Check duplicate questions
print("\nDuplicate Questions:")
print(df["query"].duplicated().sum())
