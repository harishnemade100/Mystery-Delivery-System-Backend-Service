import logging
from app.delivery.utils import euclidean_distance

logger = logging.getLogger(__name__)


class DeliverySystem:
    def __init__(self, data):
        logger.info("Initializing DeliverySystem")

        # -------- Normalize wrapper --------
        data = self._extract_input(data)

        # -------- Warehouses --------
        # Supports:
        # { "W1": [0,0] } OR [{ "id": "W1", "location": [0,0] }]
        if isinstance(data["warehouses"], dict):
            self.warehouses = data["warehouses"]
        else:
            self.warehouses = {
                w["id"]: w["location"]
                for w in data["warehouses"]
            }

        # -------- Agents --------
        # Supports:
        # { "A1": [1,1] } OR [{ "id": "A1", "location": [1,1] }]
        if isinstance(data["agents"], dict):
            self.agents = {
                aid: {"location": loc, "distance": 0.0}
                for aid, loc in data["agents"].items()
            }
        else:
            self.agents = {
                a["id"]: {"location": a["location"], "distance": 0.0}
                for a in data["agents"]
            }

        # -------- Packages --------
        # Supports MANY schemas safely
        self.packages = []
        raw_packages = data["packages"]

        if isinstance(raw_packages, dict):
            for pid, p in raw_packages.items():
                self.packages.append(self._normalize_package(pid, p))
        else:
            for p in raw_packages:
                self.packages.append(
                    self._normalize_package(p.get("id"), p)
                )

        if not self.agents:
            raise ValueError("No agents available")
        if not self.warehouses:
            raise ValueError("No warehouses available")

        self.delivered_packages = []

    # -------------------------------------------------
    # Helpers
    # -------------------------------------------------
    def _extract_input(self, data):
        if not isinstance(data, dict):
            raise ValueError("Invalid input format")

        for key in ("input", "test_case", "data"):
            if key in data:
                return data[key]

        return data

    def _normalize_package(self, pid, p):
        """
        Handles:
        warehouse_id
        warehouse
        source
        from -> warehouse_id
        """
        warehouse_id = (
            p.get("warehouse_id")
            or p.get("warehouse")
            or p.get("source")
            or p.get("from", {}).get("warehouse_id")
        )

        if not warehouse_id:
            raise ValueError(f"Package {pid} missing warehouse reference")

        destination = p.get("destination") or p.get("to")
        if not destination:
            raise ValueError(f"Package {pid} missing destination")

        return {
            "id": pid,
            "warehouse_id": warehouse_id,
            "destination": destination
        }

    # -------------------------------------------------
    # Core Logic
    # -------------------------------------------------
    def find_nearest_agent(self, warehouse_location):
        return min(
            self.agents.items(),
            key=lambda a: euclidean_distance(
                a[1]["location"], warehouse_location
            )
        )[0]

    def deliver_packages(self):
        logger.info("Delivering packages")

        for package in self.packages:
            warehouse_location = self.warehouses[package["warehouse_id"]]
            agent_id = self.find_nearest_agent(warehouse_location)
            agent = self.agents[agent_id]

            distance = (
                euclidean_distance(agent["location"], warehouse_location)
                + euclidean_distance(
                    warehouse_location, package["destination"]
                )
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
