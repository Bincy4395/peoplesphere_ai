
from ml.prediction_service import hr_service


questions = [
    "How can I apply for sick leave?",
    "Where can I download my salary slip?",
    "How do I check my attendance?",
    "What documents are required for joining?"
]

print("\n========== HR PREDICTIONS ==========")

for question in questions:

    category = hr_service.predict(question)

    print("\nQuestion:", question)
    print("Predicted Category:", category)
