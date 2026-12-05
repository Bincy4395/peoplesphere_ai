
from fastapi.testclient import TestClient

from ml.api import app


# Create test client
client = TestClient(app)


# Test 1: Health endpoint
def test_health_check():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "healthy",
        "service": "HR Classification API"
    }


# Test 2: Leave query prediction
def test_leave_prediction():

    response = client.post(
        "/predict",
        json={
            "query": "How can I apply for sick leave?"
        }
    )

    assert response.status_code == 200

    assert response.json()["predicted_category"] == "LEAVE"


# Test 3: Payroll query prediction
def test_payroll_prediction():

    response = client.post(
        "/predict",
        json={
            "query": "Where can I download my salary slip?"
        }
    )

    assert response.status_code == 200

    assert response.json()["predicted_category"] == "PAYROLL"


# Test 4: Attendance query prediction
def test_attendance_prediction():

    response = client.post(
        "/predict",
        json={
            "query": "How do I check my attendance?"
        }
    )

    assert response.status_code == 200

    assert response.json()["predicted_category"] == "ATTENDANCE"


# Test 5: Empty query
def test_empty_query():

    response = client.post(
        "/predict",
        json={
            "query": ""
        }
    )

    assert response.status_code == 400

    assert response.json()["detail"] == "HR query cannot be empty"


# Test 6: Missing query field
def test_missing_query():

    response = client.post(
        "/predict",
        json={}
    )

    assert response.status_code == 422
