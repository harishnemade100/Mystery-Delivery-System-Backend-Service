import logging
from delivery.utils import euclidean_distance

# add logging
logger = logging.getLogger(__name__)


class DeliverySystem:
    def __init__(self, data):
        self.warehouses = {w["id"]: w["location"] for w in data["warehouses"]}
        self.agents = {
            a["id"]: {"location": a["location"], "distance": 0.0}
            for a in data["agents"]
        }
        self.packages = data["packages"]
        self.delivered_packages = []

        if not self.agents:
            raise ValueError("No agents available")
        if not self.warehouses:
            raise ValueError("No warehouses available")

    def find_nearest_agent(self, warehouse_location):
        nearest_agent = min(
            self.agents.items(),
            key=lambda a: euclidean_distance(a[1]["location"], warehouse_location)
        )
        return nearest_agent[0]

    def deliver_packages(self):
        for package in self.packages:
            warehouse_location = self.warehouses[package["warehouse_id"]]
            agent_id = self.find_nearest_agent(warehouse_location)
            agent = self.agents[agent_id]

            distance = (
                euclidean_distance(agent["location"], warehouse_location) +
                euclidean_distance(warehouse_location, package["destination"])
            )

            agent["distance"] += distance
            agent["location"] = package["destination"]

            self.delivered_packages.append({
                "package_id": package["id"],
                "agent_id": agent_id,
                "distance": round(distance, 2)
            })

    def generate_report(self):
        return {
            "delivered_packages": self.delivered_packages,
            "agent_distances": {
                aid: round(a["distance"], 2)
                for aid, a in self.agents.items()
            },
            "most_efficient_agent": min(
                self.agents.items(),
                key=lambda a: a[1]["distance"]
            )[0]
        }
