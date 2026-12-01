from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_loan():
    response = client.post(
        "/api/v1/calculator/loan",
        json={"total_business_cost": 1000000, "own_money": 100000},
    )
    assert response.status_code == 200
    assert response.json()["required_loan"] == 900000

def test_emi():
    response = client.post(
        "/api/v1/calculator/emi",
        json={
            "loan_amount": 900000,
            "interest_rate": 10,
            "loan_period_years": 5,
        },
    )
    assert response.status_code == 200
    assert response.json()["monthly_emi"] > 0
