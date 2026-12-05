
from ml.prediction_service import hr_service


test_queries = [
    "I want to apply for annual leave",
    "My attendance is not updated",
    "I need my salary slip",
    "How do I complete employee onboarding?",
    "Where can I find the employee handbook"
]

print("\n========== REGISTRY MODEL PREDICTION TEST ==========")

for query in test_queries:

    prediction = hr_service.predict(query)

    print("\nQuery:", query)
    print("Predicted Category:", prediction)


# Empty query validation
try:

    hr_service.predict("")

except ValueError as error:

    print("\nEmpty Query Validation:", error)
