
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from ml.prediction_service import hr_service


# 1. Create FastAPI application
app = FastAPI(
    title="PeopleSphere HR Classification API",
    description="ML API for classifying employee HR queries",
    version="1.0.0"
)


# 2. Define request schema
class HRQueryRequest(BaseModel):
    query: str


# 3. Define health endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "HR Classification API"
    }


# 4. Define prediction endpoint
@app.post("/predict")
def predict_query(request: HRQueryRequest):

    try:
        # Call prediction service
        prediction = hr_service.predict(request.query)

        return {
            "query": request.query,
            "predicted_category": prediction
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
