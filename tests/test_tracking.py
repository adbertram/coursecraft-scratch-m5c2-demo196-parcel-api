from fastapi.testclient import TestClient

from parcel.app import app

client = TestClient(app)


def test_get_shipment_returns_status():
    response = client.get("/shipments/PCL-1001")
    assert response.status_code == 200
    assert response.json() == {"shipment_id": "PCL-1001", "status": "in transit"}
