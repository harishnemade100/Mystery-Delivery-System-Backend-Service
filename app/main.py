import logging
from fastapi import FastAPI, HTTPException, UploadFile, File
import json as jsonlib
from app.delivery.service import DeliverySystem
from app.delivery.models import DeliveryRequest, DeliveryResponse
from app.utils.service import run_simulation

app = FastAPI(
    title="Mystery Delivery System",
    description="FastBox delivery simulation backend",
    version="1.0.0"
)

def run():
    return run_simulation()

@app.post("/deliveries/simulate", response_model=DeliveryResponse)
def simulate_delivery(request: DeliveryRequest):
    try:
        system = DeliverySystem(request.dict())
        system.deliver_packages()
        return system.generate_report()
    except Exception as e:
        logging.error(str(e))
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/deliveries/simulate-from-file", response_model=DeliveryResponse)
async def simulate_from_file(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        data = jsonlib.loads(contents)

        system = DeliverySystem(data)
        system.deliver_packages()
        return system.generate_report()

    except jsonlib.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid JSON file")

    except Exception as e:
        logging.exception("Simulation failed")
        raise HTTPException(status_code=500, detail=str(e))
