
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    confusion_matrix,
    ConfusionMatrixDisplay
)

# Step 1: Load dataset
df = pd.read_csv("ml/data/hr_queries_cleaned.csv")

X = df["cleaned_query"]
y = df["label"]

# Step 2: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Step 3: Create pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Step 4: Train model
model.fit(X_train, y_train)

# Step 5: Predict test data
y_pred = model.predict(X_test)

# Step 6: Generate confusion matrix
labels = model.classes_

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=labels
)

print("\n========== CONFUSION MATRIX ==========")
print("Labels:", labels)
print(cm)

# Step 7: Visualize confusion matrix
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=labels
)

display.plot(
    cmap="Blues",
    xticks_rotation=45
)

plt.title("HR Query Classification - Confusion Matrix")
plt.tight_layout()
plt.savefig("ml/confusion_matrix.png")
plt.show()


# Step 8: Find incorrect predictions

error_df = pd.DataFrame({
    "query": X_test.values,
    "actual": y_test.values,
    "predicted": y_pred
})

errors = error_df[
    error_df["actual"] != error_df["predicted"]
]

print("\n========== ERROR ANALYSIS ==========")

if errors.empty:
    print("No incorrect predictions found.")

else:
    for index, row in errors.iterrows():

        print("\nQuestion:", row["query"])
        print("Actual Category:", row["actual"])
        print("Predicted Category:", row["predicted"])
        print("Error: Misclassification")

# Step 9: Save error records

errors.to_csv(
    "ml/data/model_errors.csv",
    index=False
)

print("\nError records saved successfully!")
