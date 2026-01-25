from pydantic import BaseModel
from typing import List, Dict, Any


class Warehouse(BaseModel):
    id: str
    location: List[float]


class Agent(BaseModel):
    id: str
    location: List[float]


class Package(BaseModel):
    id: str
    warehouse_id: str
    destination: List[float]


class DeliveryRequest(BaseModel):
    warehouses: List[Warehouse]
    agents: List[Agent]
    packages: List[Package]


class DeliveryResponse(BaseModel):
    delivered_packages: List[Dict[str, Any]]
    agent_distances: Dict[str, float]
    most_efficient_agent: str
