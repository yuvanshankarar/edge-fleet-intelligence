<div align="center">

# 🚚 Edge Fleet Intelligence System

### AI-Powered Smart Yard Management Platform using Computer Vision, Machine Learning & Generative AI

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi)
![React](https://img.shields.io/badge/React-Frontend-61DAFB?style=for-the-badge&logo=react)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-336791?style=for-the-badge&logo=postgresql)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Computer%20Vision-red?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**An enterprise-grade AI platform that automates truck entry, yard operations, appointment management, and logistics intelligence using Computer Vision, Machine Learning, and AI-powered decision support.**

</div>

---

# 📖 Project Overview

Edge Fleet Intelligence System is an intelligent logistics platform designed to automate commercial vehicle movement inside manufacturing plants, warehouses, logistics parks, and distribution centers.

The platform combines **Computer Vision**, **Machine Learning**, **FastAPI**, **React**, **PostgreSQL**, and **Generative AI** to optimize gate operations, yard allocation, fleet monitoring, and operational decision-making.

---

# 🚀 Key Features

- 🚛 AI Vehicle Detection using YOLOv8
- 🔤 OCR-Based License Plate Recognition
- 📋 Vehicle Registry Verification
- 📅 Appointment Scheduling
- 🏢 Smart Yard & Bay Allocation
- 👷 Crew Assignment
- 📊 Fleet Operations Dashboard
- 📈 Congestion Monitoring
- ⏱️ Dwell Time Analytics
- 📉 SLA Breach Monitoring
- 📦 Fleet Forecasting (XGBoost)
- ❤️ Real-Time System Health Monitoring
- 🤖 AI Operations Copilot (LLM Powered)
- 🔒 JWT Authentication
- 📡 REST API Architecture

---

# 🏗️ System Architecture

```
IP Camera
      │
      ▼
YOLOv8 Vehicle Detection
      │
      ▼
OCR Plate Recognition
      │
      ▼
Vehicle Registry
      │
      ▼
Appointment Validation
      │
      ▼
AI Yard Assignment
      │
      ▼
Gate Approval
      │
      ▼
FastAPI Backend
      │
      ▼
PostgreSQL Database
      │
      ▼
React Enterprise Dashboard
      │
      ▼
AI Operations Copilot
```

---

# 📊 Dashboard Modules

### Fleet Dashboard

- Fleet KPIs
- Vehicle Statistics
- Congestion Analysis
- Live Operations

---

### AI Yard Manager

- Vehicle Verification
- Automatic Bay Assignment
- Crew Assignment
- Yard Occupancy
- Gate Operations

---

### Vehicle Detection

- YOLOv8 Detection
- OCR Plate Recognition
- Auto Approval
- Live Camera Feed

---

### Appointment Management

- Schedule Management
- Arrival Tracking
- Appointment Status

---

### Dwell Analytics

- Average Dwell Time
- Maximum Dwell
- Yard Utilization
- Historical Analytics

---

### SLA Monitoring

- SLA Breach Detection
- Delayed Vehicle Tracking
- Operational Alerts

---

### Fleet Forecasting

- XGBoost Prediction
- Fleet Demand Forecast
- Throughput Prediction

---

### System Health

- AI Model Status
- Storage Monitoring
- Network Health
- API Health
- System Uptime

---

### AI Operations Copilot

Powered by LLMs through OpenRouter.

Supports:

- Yard Analytics
- Congestion Analysis
- Fleet Intelligence
- Operational Recommendations
- Bay Optimization
- Crew Optimization
- SLA Analysis

---

# 🛠️ Technology Stack

## Frontend

- React
- Vite
- Axios
- Chart.js
- Recharts

## Backend

- FastAPI
- Python
- JWT Authentication
- REST APIs

## AI & Machine Learning

- YOLOv8
- OpenCV
- XGBoost
- OpenRouter LLM
- OCR

## Database

- PostgreSQL

---

# 📂 Project Structure

```
edge-fleet-intelligence/

│
├── backend/
│   ├── models/
│   ├── uploads/
│   ├── requirements.txt
│   ├── main.py
│   └── .env.example
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── screenshots/
│
├── docs/
│
├── README.md
├── LICENSE
├── docker-compose.yml
└── .gitignore
```

---

# 📸 Screenshots

Add screenshots here.

```
screenshots/

dashboard.png

ai-yard-manager.png

vehicle-detection.png

system-health.png

congestion.png

architecture.png
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/yuvanshankarar/edge-fleet-intelligence.git

cd edge-fleet-intelligence
```

---

## Backend

```bash
cd backend

python -m venv .venv

source .venv/bin/activate
```

Windows

```bash
.venv\Scripts\activate
```

Install packages

```bash
pip install -r requirements.txt
```

Create

```
backend/.env
```

Run

```bash
uvicorn main:app --reload
```

---

## Frontend

```bash
cd frontend

npm install

npm run dev
```

---

# 🔑 Environment Variables

Create

```
backend/.env
```

Example

```env
OPENROUTER_API_KEY=your_api_key

DATABASE_HOST=localhost

DATABASE_PORT=5432

DATABASE_NAME=edgefleet

DATABASE_USER=postgres

DATABASE_PASSWORD=password

SECRET_KEY=your_secret_key
```

---

# 📈 Business Value

The system is designed to improve logistics efficiency by:

- Reducing truck waiting time
- Optimizing yard utilization
- Automating gate approvals
- Reducing operational costs
- Improving throughput
- Monitoring SLA compliance
- Supporting AI-driven operational decisions

---

# 🔮 Future Enhancements

- Multi-Agent AI
- Digital Twin Yard
- RFID Integration
- GPS Fleet Tracking
- SAP Integration
- Blue Yonder Integration
- Kafka Streaming
- Redis Cache
- Docker Deployment
- Kubernetes Orchestration
- Predictive Maintenance
- Edge AI Devices (Jetson)

---

# 👨‍💻 Author

**Yuvan Shankar A**

AI & Data Science Engineer

GitHub:
https://github.com/yuvanshankarar

LinkedIn:
 linkedin.com/in/yuvanshankar-ar-68984735b 

---

# ⭐ If you found this project useful

Please consider giving it a ⭐ on GitHub.

---

# 📜 License

This project is licensed under the MIT License.
