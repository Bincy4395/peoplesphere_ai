
import pandas as pd

# Step 1: Load dataset
df = pd.read_csv("ml/data/hr_queries.csv")

# Step 2: Define allowed labels
allowed_labels = {
    "LEAVE",
    "ATTENDANCE",
    "PAYROLL",
    "ONBOARDING",
    "OTHER"
}

# Step 3: Check invalid labels
invalid_labels = set(df["label"].unique()) - allowed_labels

if invalid_labels:
    print("Invalid labels found:", invalid_labels)
else:
    print("All labels are valid!")

# Step 4: Display questions category-wise
for label in sorted(allowed_labels):

    print(f"\n{'=' * 50}")
    print(f"CATEGORY: {label}")
    print("=" * 50)

    category_data = df[df["label"] == label]

    for index, row in category_data.iterrows():
        print(f"{index + 1}. {row['query']}")

# Step 5: Display label distribution
print("\nLabel Distribution:")
print(df["label"].value_counts())
