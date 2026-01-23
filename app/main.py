from fastapi import FastAPI, HTTPException
from app.delivery.service import DeliverySystem
from app.delivery.models import DeliveryRequest, DeliveryResponse
import logging

logging.basicConfig(level=logging.INFO)

app = FastAPI(
    title="Mystery Delivery System",
    description="FastBox delivery simulation backend",
    version="1.0.0"
)


@app.post("/deliveries/simulate", response_model=DeliveryResponse)
def simulate_delivery(request: DeliveryRequest):
    try:
        system = DeliverySystem(request.dict())
        system.deliver_packages()
        return system.generate_report()
    except Exception as e:
        logging.error(str(e))
        raise HTTPException(status_code=400, detail=str(e))
