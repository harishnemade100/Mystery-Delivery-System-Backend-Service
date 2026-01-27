# 🚚 FastBox Logistics Simulator

FastBox is a **full-stack logistics simulation platform** that models real-world delivery operations using a **FastAPI backend**, **automated test cases**, **Docker**, and an **interactive Streamlit dashboard** with real-road animated vehicle movement.

This project is designed to be:
- ✅ Assignment-ready  
- ✅ Portfolio-ready  
- ✅ Interview-ready  

---

## 📌 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Backend Setup (FastAPI)](#backend-setup-fastapi)
- [API Endpoints](#api-endpoints)
- [Running Test Cases](#running-test-cases)
- [Docker Setup](#docker-setup)
- [Streamlit Simulator](#streamlit-simulator)
- [Simulation Capabilities](#simulation-capabilities)
- [Technical Highlights](#technical-highlights)
- [Future Enhancements](#future-enhancements)

---

## 🧠 Overview

FastBox simulates a day-to-day logistics operation where:
- Warehouses dispatch packages
- Agents are dynamically assigned
- Deliveries are optimized
- Vehicles move along **real road routes**
- Results are visualized in an animated dashboard

The backend exposes APIs, while the frontend visualizes the same logic interactively.

---

## ✨ Features

### Backend (FastAPI)
- Delivery assignment engine
- Nearest-agent selection
- Distance calculation
- Robust input normalization
- JSON & file-upload simulation
- Pydantic v2 compatible models
- Structured logging & error handling

### Frontend (Streamlit)
- Real-map logistics simulator
- Smooth animated vehicle movement
- Road-snapped routing (OSRM)
- Multi-delivery per vehicle
- Warehouse → Delivery → Return flow
- Clean dark-mode UI
- API documentation page

### DevOps & Testing
- Automated test case runner
- Dockerized backend service
- Swagger UI for API testing
- Clean, scalable project layout

---

## 🗂️ Project Structure

FastBox-Logistics-Simulator/
│
├── README.md                         # Project documentation
├── .gitignore                        # Git ignore rules
│
├── backend/                          # FastAPI backend service
│   │
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                   # FastAPI entry point
│   │   │
│   │   └── delivery/
│   │       ├── __init__.py
│   │       ├── service.py            # Core delivery & simulation logic
│   │       ├── models.py             # Pydantic models
│   │       └── utils.py              # Distance & helper functions
│   │
│   ├── tests/
│   │   ├── test_case_1.json
│   │   ├── test_case_2.json
│   │   ├── test_case_3.json
│   │   └── ...                       # All assignment test cases
│   │
│   ├── run_test_case.py              # Auto-run all test cases
│   ├── requirements.txt              # Backend dependencies
│   └── Dockerfile                    # Backend Docker image
│
├── streamlit_app/                    # Frontend visualization
│   │
│   ├── app.py                        # Streamlit main app
│   ├── requirements.txt              # Streamlit dependencies
│   │
│   ├── assets/
│   │   ├── lottie/
│   │   │   ├── truck.json             # Truck animation
│   │   │   ├── warehouse.json         # Warehouse animation
│   │   │   └── delivery.json          # Success animation
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── routing.py                # OSRM routing logic
│   │   ├── animation.py              # Map animation helpers
│   │   └── simulation.py             # Simulation logic
│   │
│   └── data/
│       └── sample_input.json          # Optional demo data
│
└── docs/                             # (Optional but recommended)
    ├── architecture.png              # System architecture diagram
    ├── api_examples.md               # API usage examples
    └── screenshots/                  # UI screenshots

---

## ⚙️ Backend Setup (FastAPI)

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
2️⃣ Run API Server
uvicorn app.main:app --reload
Swagger UI:

http://localhost:8000/docs
📡 API Endpoints
▶ POST /deliveries/simulate
Simulate delivery using JSON input.

Request

{
  "warehouses": [{"id": "W1", "location": [0, 0]}],
  "agents": [{"id": "A1", "location": [1, 1]}],
  "packages": [
    {"id": "P1", "warehouse_id": "W1", "destination": [5, 5]}
  ]
}
Response

{
  "delivered_packages": [
    {"package_id": "P1", "agent_id": "A1", "distance": 7.07}
  ],
  "agent_distances": {"A1": 7.07},
  "most_efficient_agent": "A1"
}
▶ POST /deliveries/simulate-from-file
Upload a JSON test case file.

Content-Type: multipart/form-data

Upload any test_case_X.json

🧪 Running Test Cases
Run all test cases at once:

python run_test_case.py
Expected output:

Passed: 10
Failed: 0
🐳 Docker Setup
Build Docker Image
docker build -t fastbox-backend .
Run Container
docker run -p 8000:8000 fastbox-backend
Swagger:

http://localhost:8000/docs
🖥️ Streamlit Simulator
Install Dependencies
pip install -r streamlit_app/requirements.txt
Run Streamlit App
streamlit run streamlit_app/app.py
Open in browser:

http://localhost:8501
🎬 Simulation Capabilities
Real OpenStreetMap background

Vehicles snap to actual road routes

Smooth animated movement

Multiple deliveries per vehicle

Warehouse → delivery → return cycle

Visualizes real logistics behavior

🧠 Technical Highlights
Schema-agnostic backend parsing

Defensive programming

OSRM road routing

Plotly Mapbox animation

Streamlit + FastAPI separation

Docker-ready architecture

🚀 Future Enhancements
ETA & fuel usage calculation

Traffic congestion modeling

Live FastAPI ↔ Streamlit sync

CI/CD pipeline

Cloud deployment

React + Mapbox frontend

👤 Author
FastBox Logistics Simulator
Built as a backend & systems engineering portfolio project.


---

### ✅ Why this README is “proper”

✔ Clean Markdown  
✔ Clear sections  
✔ Recruiter-friendly  
✔ GitHub-ready  
✔ Professional tone  
✔ Easy to extend  

If you want, I can also:
- Add **screenshots section**
- Add **architecture diagram**
- Create **college-submission version**
- Optimize wording for **resume projects**

Just tell me 👍
