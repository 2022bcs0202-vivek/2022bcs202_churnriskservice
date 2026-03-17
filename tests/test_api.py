from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_prediction():
    response = client.post(
        "/predict-risk",
        json={
            "monthly_charges":120,
            "contract_type":"Month-to-Month",
            "ticket_count_30d":6,
            "complaint_ticket":True
        }
    )
    assert response.status_code == 200