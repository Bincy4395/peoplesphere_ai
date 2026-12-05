
import joblib

from pathlib import Path


class HRPredictionService:

    def __init__(self):

        # Saved model location
        model_path = Path("ml/models/hr_classifier.joblib")

        # Load model only once
        self.model = joblib.load(model_path)

        print("HR Prediction Service initialized!")

    def predict(self, query: str) -> str:

        # Validate input
        if not query or not query.strip():
            raise ValueError("HR query cannot be empty")

        # Predict category
        prediction = self.model.predict([query])[0]

        return prediction


# Create service instance
hr_service = HRPredictionService()
