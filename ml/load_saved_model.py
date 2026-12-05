
import joblib

from pathlib import Path

# 1. Get saved model path
model_path = Path("ml/models/hr_classifier.joblib")

# 2. Load saved model
loaded_model = joblib.load(model_path)

print("Model loaded successfully!")

# 3. New HR queries
questions = [
    "How can I apply for sick leave?",
    "Where can I download my salary slip?",
    "How do I check my attendance?",
    "What documents are needed for joining?"
]

# 4. Predict categories
predictions = loaded_model.predict(questions)

# 5. Display predictions
print("\n========== HR QUERY PREDICTIONS ==========")

for question, prediction in zip(questions, predictions):
    print("\nQuestion:", question)
    print("Predicted Category:", prediction)
