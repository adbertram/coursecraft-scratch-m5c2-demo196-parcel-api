from fastapi import FastAPI

from parcel.rates import quote
from parcel.tracking import shipment_status

app = FastAPI(title="parcel-api")


@app.get("/rates/{weight_kg}")
def get_rate(weight_kg: float) -> dict:
    return {"weight_kg": weight_kg, "price": quote(weight_kg)}


@app.get("/shipments/{shipment_id}")
def get_shipment(shipment_id: str) -> dict:
    return {"shipment_id": shipment_id, "status": shipment_status(shipment_id)}
