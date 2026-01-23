from pydantic import BaseModel

class Location(BaseModel):
    __root__: list[float]


class Warehouse(BaseModel):
    id: str
    location: list[float]


class Agent(BaseModel):
    id: str
    location: list[float]


class Package(BaseModel):
    id: str
    warehouse_id: str
    destination: list[float]


class DeliveryRequest(BaseModel):
    warehouses: list[Warehouse]
    agents: list[Agent]
    packages: list[Package]


class DeliveryResponse(BaseModel):
    delivered_packages: list[dict[str, any]]
    agent_distances: dict[str, float]
    most_efficient_agent: str
