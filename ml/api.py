
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from ml.prediction_service import hr_service


# --------------------------------------------------
# 1. Create FastAPI application
# --------------------------------------------------

app = FastAPI(
    title="PeopleSphere HR Classification API",
    description="ML API for classifying employee HR queries",
    version="1.0.0"
)


# --------------------------------------------------
# 2. Configure CORS
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# 3. Define request schema
# --------------------------------------------------

class HRQueryRequest(BaseModel):
    query: str


# --------------------------------------------------
# 4. Root endpoint
# --------------------------------------------------

@app.get("/")
def root():
    return {
        "message": "Welcome to PeopleSphere HR Classification API",
        "docs": "/docs"
    }


# --------------------------------------------------
# 5. Health check endpoint
# --------------------------------------------------

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "HR Classification API"
    }


# --------------------------------------------------
# 6. Prediction endpoint
# --------------------------------------------------

@app.post("/predict")
def predict_query(request: HRQueryRequest):

    try:

        # Call ML prediction service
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

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail="Internal prediction error"
        ) from error
