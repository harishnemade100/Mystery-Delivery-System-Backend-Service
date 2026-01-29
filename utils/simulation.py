import random
import math

def dist(a, b):
    return math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)

def run_simulation():
    agents = {
        "A1": {"pos": [0, 0], "distance": 0},
        "A2": {"pos": [10, 10], "distance": 0},
    }

    packages = [
        {"id": "P1", "dest": (5, 5)},
        {"id": "P2", "dest": (8, 2)},
    ]

    frames = []

    for pkg in packages:
        agent_id = random.choice(list(agents.keys()))
        agent = agents[agent_id]

        d = dist(agent["pos"], pkg["dest"])
        agent["distance"] += d
        agent["pos"] = list(pkg["dest"])

        frames.append({
            "agents": agents.copy(),
            "package": pkg
        })

    agents_summary = [
        {"agent_id": k, "total_distance": round(v["distance"], 2)}
        for k, v in agents.items()
    ]

    best_agent = min(agents_summary, key=lambda x: x["total_distance"])

    return {
        "frames": frames,
        "delivered_packages": packages,
        "agents": agents_summary,
        "best_agent": best_agent
    }
