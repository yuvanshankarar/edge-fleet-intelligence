from fastapi import (
    FastAPI,
    UploadFile,
    File,
    WebSocket
)
import psutil
import shutil
import time

BOOT_TIME = psutil.boot_time()


from fastapi.websockets import (
    WebSocketDisconnect
)

from fastapi.middleware.cors import (
    CORSMiddleware
)

from fastapi.staticfiles import (
    StaticFiles
)

from fastapi.responses import (
    FileResponse
)

from pydantic import BaseModel

from passlib.context import (
    CryptContext
)

from datetime import (
    datetime,
    timedelta
)

from video_stream import generate_frames
import video_stream
from gate_camera import generate_gate_frames
from fastapi.responses import StreamingResponse

import asyncio
import threading
import random
import time
import math
import csv
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(

    api_key=os.getenv(
        "OPENROUTER_API_KEY"
    ),

    base_url=
    "https://openrouter.ai/api/v1"
)

from jose import jwt
from jose import JWTError

from passlib.context import CryptContext

from fastapi import Depends
from fastapi import HTTPException
from fastapi.security import HTTPBearer
from fastapi.security import HTTPAuthorizationCredentials

import psutil
import joblib

from database import (
    conn,
    cursor
)

from auth import (
    create_access_token
)

from detector import (
    detect_vehicles
)

from video_detector import (
    detect_video
)

from db_operations import (
    save_vehicle_log,
    get_vehicle_history
)

from lstm_forecast import (
    predict_traffic
)

SECRET_KEY = "EDGE_FLEET_SECRET"

ALGORITHM = "HS256"

security = HTTPBearer()

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

# ----------------------------------
# TOKEN VALIDATOR
# ----------------------------------

def verify_token(

    credentials:
    HTTPAuthorizationCredentials =
    Depends(security)

):

    token = credentials.credentials

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        return payload

    except Exception as e:

        print(
            "TOKEN ERROR:",
            str(e)
        )

        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )

clients = []

"""
async def broadcast_status(data):

    disconnected = []

    for client in clients:

        try:

            await client.send_json(
                data
            )

        except asyncio.CancelledError:

            print(
                "WebSocket task cancelled"
            )

            disconnected.append(
                client
            )

        except Exception as e:

            print(
                f"❌ Broadcast Error: {e}"
            )

            disconnected.append(
                client
            )

    for client in disconnected:

        if client in clients:

            clients.remove(
                client
            )
            """

# Existing models

model = joblib.load(
    "xgboost_model.pkl"
)

label_encoder = joblib.load(
    "label_encoder.pkl"
)

# Fleet forecast model

FLEET_MODEL = joblib.load(
    "models/fleet_forecast.pkl"
)

from detector import detect_vehicles

from db_operations import (
    save_vehicle_log,
    get_vehicle_history
)

import random
import csv
import os

app = FastAPI()

# Serve annotated detection images
app.mount(
    "/detections",
    StaticFiles(directory="detections"),
    name="detections"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class RegisterRequest(BaseModel):
    username: str
    password: str

class LoginRequest(BaseModel):
    username: str
    password: str 

 # ==================================
# AUTO VEHICLE APPROVAL FUNCTION
# ==================================

def auto_assign_vehicle(plate):

    global LATEST_GATE_EVENT

    cursor.execute(
        """
        SELECT plate_number
        FROM vehicle_registry
        WHERE plate_number=%s
        """,
        (plate,)
    )

    vehicle = cursor.fetchone()

    if not vehicle:
        return False

    cursor.execute(
        """
        SELECT plate_number
        FROM yard_assignments
        WHERE plate_number=%s
        """,
        (plate,)
    )

    existing = cursor.fetchone()

    if existing:
        return True

    # ==========================
    # APPOINTMENT CHECK
    # ==========================

    cursor.execute(
        """
        SELECT assigned_bay
        FROM appointments
        WHERE plate_number=%s
        AND status='SCHEDULED'
        """,
        (plate,)
    )

    appointment = cursor.fetchone()

    if appointment:

        bay = appointment[0]

    else:

        return False

    # ==========================
    # CREW ASSIGNMENT
    # ==========================

    crew = random.choice([
        "Crew Alpha",
        "Crew Bravo",
        "Crew Charlie",
        "Crew Delta"
    ])

    # ==========================
    # YARD ASSIGNMENT
    # ==========================

    cursor.execute(
        """
        INSERT INTO yard_assignments
        (
            plate_number,
            assigned_bay,
            assigned_crew,
            approval_status
        )
        VALUES (%s,%s,%s,%s)
        """,
        (
            plate,
            bay,
            crew,
            "APPROVED"
        )
    )

    # ==========================
    # GATE ENTRY LOG
    # ==========================

    cursor.execute(
        """
        INSERT INTO gate_entry_log
        (
            plate_number,
            assigned_bay,
            status,
            site_id,
            gate_id
        )
        VALUES (%s,%s,%s,%s,%s)
        """,
        (
            plate,
            bay,
            "APPROVED",
            1,
            1
        )
    )
    # ==========================
# DWELL EVENT START
# ==========================

    cursor.execute(
    """
    INSERT INTO dwell_events
    (
        plate_number,
        assigned_bay,
        entry_time,
        status
    )
    VALUES
    (
        %s,
        %s,
        NOW(),
        'IN_YARD'
    )
    """,
    (
        plate,
        bay
    )
)

    # ==========================
    # UPDATE APPOINTMENT STATUS
    # ==========================

    cursor.execute(
        """
        UPDATE appointments
        SET status='ARRIVED'
        WHERE plate_number=%s
        """,
        (plate,)
    )

    conn.commit()

    LATEST_GATE_EVENT = {

        "plate": plate,

        "status": "APPROVED",

        "bay": bay,

        "crew": crew,

        "time": datetime.now().strftime(
            "%I:%M:%S %p"
        )
    }

    return True
@app.post("/signup")
def signup(user: RegisterRequest):

    cursor.execute(
        """
        SELECT * FROM users
        WHERE username=%s
        """,
        (user.username,)
    )

    existing = cursor.fetchone()

    if existing:
        return {
            "error": "User already exists"
        }

    hashed_password = pwd_context.hash(
        user.password
    )

    cursor.execute(
        """
        INSERT INTO users(username,password)
        VALUES(%s,%s)
        """,
        (
            user.username,
            hashed_password
        )
    )

    conn.commit()

    return {
        "message": "User registered successfully"
    }



@app.post("/login")
def login(data: LoginRequest):

    cursor.execute(
        """
        SELECT
            id,
            username,
            password
        FROM users
        WHERE username=%s
        """,
        (data.username,)
    )

    user = cursor.fetchone()

    if not user:

        raise HTTPException(
            status_code=401,
            detail="Invalid username"
        )

    valid = pwd_context.verify(
        data.password,
        user[2]
    )

    if not valid:

        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    token = jwt.encode(
        {
            "sub": user[1]
        },
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return {

        "access_token": token,

        "token_type": "bearer"
    }
class LoginRequest(BaseModel):
    username: str
    password: str


class AIQuestion(BaseModel):
    question: str

@app.post("/ask-yard-ai")
def ask_yard_ai(data: AIQuestion):

    question = data.question.strip()

    # ==========================
    # TOTAL TRUCKS
    # ==========================

    cursor.execute("""
    SELECT COUNT(*)
    FROM gate_entry_log
    """)
    total_trucks = cursor.fetchone()[0]

    # ==========================
    # MOST USED BAY
    # ==========================

    cursor.execute("""
    SELECT
        assigned_bay,
        COUNT(*)
    FROM gate_entry_log
    GROUP BY assigned_bay
    ORDER BY COUNT(*) DESC
    LIMIT 1
    """)

    bay_info = cursor.fetchone()

    busiest_bay = bay_info[0] if bay_info else "Unknown"
    bay_vehicle_count = bay_info[1] if bay_info else 0

    # ==========================
    # MOST ACTIVE GATE
    # ==========================

    cursor.execute("""
    SELECT
        gate_id,
        COUNT(*)
    FROM gate_entry_log
    GROUP BY gate_id
    ORDER BY COUNT(*) DESC
    LIMIT 1
    """)

    gate_info = cursor.fetchone()

    busiest_gate = gate_info[0] if gate_info else "Unknown"
    gate_vehicle_count = gate_info[1] if gate_info else 0

    # ==========================
    # MOST ACTIVE CREW
    # ==========================

    cursor.execute("""
    SELECT
        assigned_crew,
        COUNT(*)
    FROM yard_assignments
    GROUP BY assigned_crew
    ORDER BY COUNT(*) DESC
    LIMIT 1
    """)

    crew_info = cursor.fetchone()

    busiest_crew = crew_info[0] if crew_info else "Unknown"
    crew_vehicle_count = crew_info[1] if crew_info else 0

    # ==========================
    # APPOINTMENTS
    # ==========================

    cursor.execute("""
    SELECT COUNT(*)
    FROM appointments
    WHERE status='SCHEDULED'
    """)

    scheduled_appointments = cursor.fetchone()[0]

    cursor.execute("""
    SELECT COUNT(*)
    FROM appointments
    WHERE status='ARRIVED'
    """)

    arrived_appointments = cursor.fetchone()[0]

    # ==========================
    # DWELL ANALYTICS
    # ==========================

    cursor.execute("""
    SELECT AVG(duration_minutes)
    FROM dwell_events
    WHERE duration_minutes IS NOT NULL
    """)

    avg_dwell = cursor.fetchone()[0]

    avg_dwell = round(avg_dwell, 2) if avg_dwell else 0

    # ==========================
    # SLA BREACHES
    # ==========================

    cursor.execute("""
    SELECT COUNT(*)
    FROM dwell_events
    WHERE duration_minutes > 30
    """)

    sla_breaches = cursor.fetchone()[0]

    # ==========================
    # SLA DETAILS
    # ==========================

    cursor.execute("""
    SELECT
        plate_number,
        assigned_bay,
        duration_minutes
    FROM dwell_events
    WHERE duration_minutes > 30
    ORDER BY duration_minutes DESC
    LIMIT 5
    """)

    sla_rows = cursor.fetchall()

    sla_context = ""

    for row in sla_rows:

        sla_context += f"""
Plate: {row[0]}
Bay: {row[1]}
Dwell Time: {row[2]} minutes

"""

    try:

        response = client.chat.completions.create(

            model="qwen/qwen-2.5-7b-instruct",

            messages=[

                {
                    "role": "system",
                    "content": f"""
You are Edge Fleet Intelligence AI.

Current Yard Status

Site:
Hosur Distribution Center

Total Trucks:
{total_trucks}

Most Used Bay:
{busiest_bay}

Vehicles Assigned To Bay:
{bay_vehicle_count}

Most Active Gate:
Gate {busiest_gate}

Vehicles Processed By Gate:
{gate_vehicle_count}

Most Active Crew:
{busiest_crew}

Vehicles Assigned To Crew:
{crew_vehicle_count}

Scheduled Appointments:
{scheduled_appointments}

Arrived Appointments:
{arrived_appointments}

Average Dwell Time:
{avg_dwell} minutes

SLA Breaches:
{sla_breaches}

SLA Violation Details:

{sla_context}

You are an enterprise logistics operations copilot.

You help with:

- Yard congestion analysis
- Gate optimization
- Bay utilization
- Crew allocation
- Throughput improvement
- Fleet movement
- Dwell time analysis
- Appointment management
- SLA monitoring
- Logistics recommendations

Always use the yard data above.

If asked:

- Which bay is overloaded → use busiest bay
- Which gate is busiest → use gate data
- Which crew is overloaded → use crew data
- Which appointments are pending → use scheduled appointments
- Which trucks are delayed → use SLA details
- Did any truck violate SLA → identify plate, bay and dwell time
- What is impacting throughput → analyze dwell time and SLA breaches
- How can we reduce congestion → provide operational actions

If SLA breaches exist:
- Explain operational impact
- Explain risk to throughput
- Recommend corrective actions

Keep responses concise, practical and professional.
"""
                },

                {
                    "role": "user",
                    "content": question
                }

            ]
        )

        answer = response.choices[0].message.content

        return {

            "question": question,

            "answer": answer,

            "yard_status": {

                "total_trucks": total_trucks,

                "most_used_bay": busiest_bay,

                "bay_vehicle_count": bay_vehicle_count,

                "most_active_gate": busiest_gate,

                "gate_vehicle_count": gate_vehicle_count,

                "most_active_crew": busiest_crew,

                "crew_vehicle_count": crew_vehicle_count,

                "scheduled_appointments": scheduled_appointments,

                "arrived_appointments": arrived_appointments,

                "average_dwell_time": avg_dwell,

                "sla_breaches": sla_breaches
            }
        }

    except Exception as e:

        print("OPENROUTER ERROR:", str(e))

        return {

            "question": question,

            "answer": f"AI Error: {str(e)}"
        }
@app.get("/")
def home():
    return {
        "message": "Edge AI Fleet Intelligence System"
    }


@app.get("/video-feed")
def video_feed():

    return StreamingResponse(
        video_stream.generate_frames(),
        media_type="multipart/x-mixed-replace; boundary=frame"
    )

@app.get("/vehicle-stats")
def vehicle_stats():

    return video_stream.LATEST_VEHICLE_STATS

@app.get("/fleet-summary")
def fleet_summary():

    global CURRENT_STATE

    latest = CURRENT_STATE

    return {

        "active_vehicles":
            latest["vehicles"],

        "utilization":
            latest["utilization"],

        "congestion":
            latest["congestion"],

        "free_slots":
            35 - latest["vehicles"],

        "waiting_time":
            latest["waiting_time"],

        "fuel_loss":
            latest["fuel_loss"],

        "co2":
            latest["co2"]
    }
# Add near top of main.py
global CURRENT_STATE
LATEST_ANALYTICS = {}
SIMULATION_HISTORY = []

CURRENT_STATE = {
    "vehicles": 0,
    "utilization": 0,
    "waiting_time": 0,
    "fuel_loss": 0,
    "co2": 0,
    "congestion": "LOW"
}
LATEST_GATE_EVENT = {

    "plate": "NONE",

    "status": "WAITING",

    "bay": "-",

    "crew": "-",

    "time": "-"
}

import csv
import os
from datetime import datetime
import random
def generate_simulation():

    global CURRENT_STATE

    # ==========================
    # SMOOTH VEHICLE MOVEMENT
    # ==========================

    if CURRENT_STATE["vehicles"] == 0:

        vehicles = random.randint(
            12,
            20
        )

    else:

        vehicles = max(
            8,
            min(
                30,
                CURRENT_STATE["vehicles"]
                +
                random.randint(
                    -3,
                    3
                )
            )
        )

    utilization = round(
        (vehicles / 35) * 100,
        1
    )

    # ==========================
    # WAITING TIME LOGIC
    # ==========================

    if utilization > 75:

        waiting_time = random.randint(
            25,
            45
        )

        congestion = "HIGH"

    elif utilization > 45:

        waiting_time = random.randint(
            15,
            30
        )

        congestion = "MEDIUM"

    else:

        waiting_time = random.randint(
            5,
            15
        )

        congestion = "LOW"

    # ==========================
    # BUSINESS METRICS
    # ==========================

    fuel_loss = round(
        vehicles *
        waiting_time *
        0.08,
        2
    )

    co2 = round(
        fuel_loss * 2.68,
        2
    )

    record = {

        "timestamp":
            datetime.now().strftime(
                "%H:%M:%S"
            ),

        "vehicles":
            vehicles,

        "utilization":
            utilization,

        "waiting_time":
            waiting_time,

        "fuel_loss":
            fuel_loss,

        "co2":
            co2,

        "congestion":
            congestion
    }

    CURRENT_STATE = record

    SIMULATION_HISTORY.append(
        record
    )

    if len(SIMULATION_HISTORY) > 1000:

        SIMULATION_HISTORY.pop(0)

    # ==========================
    # SAVE TRAINING DATA
    # ==========================

    os.makedirs(
        "datasets",
        exist_ok=True
    )

    csv_file = (
        "datasets/simulation_history.csv"
    )

    file_exists = os.path.isfile(
        csv_file
    )

    with open(
        csv_file,
        "a",
        newline=""
    ) as f:

        writer = csv.writer(f)

        if not file_exists:

            writer.writerow([
                "vehicles",
                "utilization",
                "waiting_time",
                "fuel_loss",
                "co2"
            ])

        writer.writerow([
            vehicles,
            utilization,
            waiting_time,
            fuel_loss,
            co2
        ])

    return record

@app.get("/appointments")
def appointments():

    cursor.execute("""
    SELECT *
    FROM appointments
    ORDER BY appointment_time DESC
    """)

    rows = cursor.fetchall()

    return {
        "appointments": rows
    }
@app.get("/appointment-summary")
def appointment_summary():

    cursor.execute("""
    SELECT COUNT(*)
    FROM appointments
    WHERE status='SCHEDULED'
    """)

    scheduled = cursor.fetchone()[0]

    cursor.execute("""
    SELECT COUNT(*)
    FROM appointments
    WHERE status='ARRIVED'
    """)

    arrived = cursor.fetchone()[0]

    return {

        "scheduled": scheduled,

        "arrived": arrived
    }
@app.get("/dwell-events")
def dwell_events():

    cursor.execute(
        """
        SELECT *
        FROM dwell_events
        ORDER BY entry_time DESC
        """
    )

    rows = cursor.fetchall()

    return {
        "events": rows
    }
@app.get("/sla-alerts")
def sla_alerts():

    cursor.execute(
        """
        SELECT
            plate_number,
            assigned_bay,
            duration_minutes
        FROM dwell_events
        WHERE duration_minutes > 30
        ORDER BY duration_minutes DESC
        """
    )

    rows = cursor.fetchall()

    alerts = []

    for row in rows:

        alerts.append({

            "plate": row[0],

            "bay": row[1],

            "dwell_time": row[2],

            "severity":
                "CRITICAL"
                if row[2] > 60
                else "WARNING"
        })

    return {

        "total_alerts":
            len(alerts),

        "alerts":
            alerts
    }
@app.get("/simulate-sla-breach")
def simulate_sla_breach():

    cursor.execute(
        """
        UPDATE dwell_events
        SET duration_minutes = 65
        WHERE plate_number='TN09AB1234'
        """
    )

    conn.commit()

    return {
        "message": "SLA Breach Simulated"
    }
@app.get("/reset-appointment")
def reset_appointment():

    cursor.execute(
        """
        UPDATE appointments
        SET status='SCHEDULED'
        WHERE plate_number='TN09AB1234'
        """
    )

    conn.commit()

    return {
        "message": "Appointment Reset"
    }
@app.get("/exit-yard/{plate}")
def exit_yard(plate: str):

    cursor.execute(
        """
        SELECT
            id,
            entry_time
        FROM dwell_events
        WHERE plate_number=%s
        AND status='IN_YARD'
        ORDER BY entry_time DESC
        LIMIT 1
        """,
        (plate,)
    )

    event = cursor.fetchone()

    if not event:

        return {
            "error": "No Active Dwell Event"
        }

    event_id = event[0]

    cursor.execute(
        """
        UPDATE dwell_events
        SET
            exit_time = NOW(),
            duration_minutes =
                EXTRACT(
                    EPOCH FROM
                    (NOW() - entry_time)
                ) / 60,
            status='COMPLETED'
        WHERE id=%s
        """,
        (event_id,)
    )

    conn.commit()

    return {
        "message": "Vehicle Exited"
    }


@app.get("/bay-optimizer")
def bay_optimizer():

    global CURRENT_STATE

    vehicles = CURRENT_STATE["vehicles"]

    available_bays = max(
        1,
        6 - (vehicles // 5)
    )

    available_crews = max(
        1,
        5 - (vehicles // 8)
    )

    recommendations = []

    for i in range(
        min(
            available_bays,
            available_crews
        )
    ):

        recommendations.append({

            "vehicle":
                f"TRK-{random.randint(1000,9999)}",

            "bay":
                f"Bay {i+1}",

            "crew":
                f"Crew {chr(65+i)}",

            "priority":
                (
                    "HIGH"
                    if vehicles > 20
                    else "MEDIUM"
                ),

            "eta":
                random.randint(
                    5,
                    20
                )
        })

    return {

        "vehicles":
            vehicles,

        "available_bays":
            available_bays,

        "available_crews":
            available_crews,

        "waiting_queue":
            max(
                0,
                vehicles - available_bays
            ),

        "recommendations":
            recommendations,

        "ai_action":
            (
                "Open Additional Bay"
                if vehicles > 25
                else "Maintain Operations"
            ),

        "benefit_waiting":
            35,

        "benefit_fuel":
            22,

        "benefit_throughput":
            18,

        "predicted_congestion":
            (
                "CRITICAL"
                if vehicles > 25
                else "HIGH"
                if vehicles > 20
                else "MEDIUM"
                if vehicles > 15
                else "LOW"
            )
    }

@app.get("/optimization-center")
def optimization_center():

    global CURRENT_STATE

    vehicles = CURRENT_STATE["vehicles"]

    utilization = CURRENT_STATE["utilization"]

    waiting_time = CURRENT_STATE["waiting_time"]

    congestion = CURRENT_STATE["congestion"]

    if vehicles > 25:

        action = "Open Bay 04"

        confidence = 94

        waiting_reduction = 35

        fuel_reduction = 22

        throughput_gain = 18

        risk = "HIGH"

    elif vehicles > 15:

        action = "Deploy Additional Crew"

        confidence = 89

        waiting_reduction = 20

        fuel_reduction = 12

        throughput_gain = 10

        risk = "MEDIUM"

    else:

        action = "Maintain Operations"

        confidence = 96

        waiting_reduction = 5

        fuel_reduction = 3

        throughput_gain = 2

        risk = "LOW"

    return {

        "vehicles":
            vehicles,

        "utilization":
            utilization,

        "waiting_time":
            waiting_time,

        "congestion":
            congestion,

        "action":
            action,

        "confidence":
            confidence,

        "waiting_reduction":
            waiting_reduction,

        "fuel_reduction":
            fuel_reduction,

        "throughput_gain":
            throughput_gain,

        "risk":
            risk
    }


@app.post("/detect-video")
async def detect_video_api(
    file: UploadFile = File(...)
):

    global LATEST_ANALYTICS

    os.makedirs(
        "uploads",
        exist_ok=True
    )

    video_path = (
        f"uploads/{file.filename}"
    )

    with open(
        video_path,
        "wb"
    ) as buffer:

        buffer.write(
            await file.read()
        )

    result = detect_video(
        video_path
    )

    # Store latest CCTV analytics
    LATEST_ANALYTICS = result

    active_vehicles = (
        result["active_vehicles"]
    )

    if active_vehicles > 20:

        congestion = "HIGH"

    elif active_vehicles > 10:

        congestion = "MEDIUM"

    else:

        congestion = "LOW"

    return {

        "active_vehicles":
            result["active_vehicles"],

        "unique_vehicles":
            result["unique_vehicles"],

        "average_dwell":
            result["average_dwell"],

        "max_dwell":
            result["max_dwell"],

        "occupied_slots":
            result["occupied_slots"],

        "free_slots":
            result["free_slots"],

        "utilization":
            result["utilization"],

        "congestion":
            congestion
    }


@app.get("/status")
async def status():

    

    hour = datetime.now().hour

    base = (
        8
        + 5 * math.sin(
            (hour - 8) * 0.5
        )
    )

    vehicle_count = int(
        base + random.randint(-2, 2)
    )

    vehicle_count = max(
        1,
        vehicle_count
    )

    if vehicle_count > 10:
        congestion = "HIGH"

    elif vehicle_count > 5:
        congestion = "MEDIUM"

    else:
        congestion = "LOW"

    allocated_bay = "Bay-3"

    save_vehicle_log(
        vehicle_count,
        congestion,
        allocated_bay
    )

    await broadcast_status({
        "vehicles": vehicle_count,
        "congestion": congestion,
        "allocated_bay": allocated_bay,
        "confidence": 92
    })

    return {
        "vehicles": vehicle_count,
        "congestion": congestion,
        "allocated_bay": allocated_bay,
        "confidence": 92,
        "image": "/detections/latest_detection.jpg"
    }

@app.get("/simulation-live")
def simulation_live():

    return CURRENT_STATE

@app.get("/simulation-history")
def simulation_history():

    return SIMULATION_HISTORY

@app.get("/history-count")
def history_count():

    return {
        "records":
            len(
                SIMULATION_HISTORY
            )
    }

def simulation_worker():

    while True:

        generate_simulation()

        time.sleep(5)


@app.on_event("startup")
def startup():

    # create first state immediately
    generate_simulation()

    thread = threading.Thread(
        target=simulation_worker,
        daemon=True
    )

    thread.start()


@app.get("/history")
def history():

    rows = get_vehicle_history()

    rows.reverse()

    return [
        {
            "time": row[0].strftime("%H:%M:%S"),
            "vehicles": row[1]
        }
        for row in rows
    ]


@app.post("/detect")
async def detect(file: UploadFile = File(...)):

    os.makedirs("uploads", exist_ok=True)

    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    detection = detect_vehicles(file_path)

    vehicle_count = detection["vehicles"]
    cars = detection["cars"]
    buses = detection["buses"]
    trucks = detection["trucks"]

    if vehicle_count > 10:
        congestion = "HIGH"
    elif vehicle_count > 5:
        congestion = "MEDIUM"
    else:
        congestion = "LOW"

    allocated_bay = "Bay-3"

    save_vehicle_log(
        vehicle_count,
        congestion,
        allocated_bay
    )

    return {
        "vehicles": vehicle_count,
        "cars": cars,
        "buses": buses,
        "trucks": trucks,
        "congestion": congestion,
        "allocated_bay": allocated_bay,
        "confidence": 92,
        "image": "/detections/latest_detection.jpg"
    }

import video_stream
import time


@app.get("/fleet-risk")
def fleet_risk():

    alerts = []

    for track_id, entry_time in (
        video_stream.vehicle_entry_times.items()
    ):

        dwell = round(
            time.time() - entry_time,
            1
        )

        if dwell > 60:

            alerts.append({

                "vehicle":
                    f"TRK-{track_id}",

                "dwell":
                    dwell,

                "risk":
                    "HIGH",

                "action":
                    "Immediate Processing Required"
            })

        elif dwell > 30:

            alerts.append({

                "vehicle":
                    f"TRK-{track_id}",

                "dwell":
                    dwell,

                "risk":
                    "MEDIUM",

                "action":
                    "Monitor Closely"
            })

    return {

        "total_alerts":
            len(alerts),

        "alerts":
            alerts
    }

@app.get("/vehicle-registry")
def vehicle_registry():

    cursor.execute("""
        SELECT
            plate_number,
            carrier,
            cargo_type,
            priority,
            status
        FROM vehicle_registry
    """)

    rows = cursor.fetchall()

    vehicles = []

    for row in rows:

        vehicles.append({

            "plate_number": row[0],
            "carrier": row[1],
            "cargo_type": row[2],
            "priority": row[3],
            "status": row[4]
        })

    return {
        "vehicles": vehicles
    }

@app.get("/verify-vehicle/{plate}")
def verify_vehicle(plate: str):

    normalized_plate = (
        plate
        .replace(" ", "")
        .upper()
    )

    cursor.execute(
        """
        SELECT
            plate_number,
            carrier,
            cargo_type,
            priority,
            status
        FROM vehicle_registry
        WHERE REPLACE(
            UPPER(plate_number),
            ' ',
            ''
        ) = %s
        """,
        (normalized_plate,)
    )

    row = cursor.fetchone()

    if not row:

        return {

            "approved": False,

            "message":
                "Unknown Vehicle"
        }

    return {

        "approved": True,

        "plate": row[0],

        "carrier": row[1],

        "cargo": row[2],

        "priority": row[3],

        "status": row[4]
    }

@app.get("/yard-approval/{plate}")
def yard_approval(plate: str):

    bays = [
        "Bay 1",
        "Bay 2",
        "Bay 3",
        "Bay 4"
    ]

    crews = [
        "Crew Alpha",
        "Crew Bravo",
        "Crew Charlie",
        "Crew Delta"
    ]

    cursor.execute(
        """
        SELECT
            plate_number,
            carrier,
            cargo_type,
            priority
        FROM vehicle_registry
        WHERE plate_number=%s
        """,
        (plate,)
    )

    row = cursor.fetchone()

    if not row:

        return {

            "approved": False,

            "message":
                "Unknown Vehicle"
        }

    return {

        "approved": True,

        "plate": row[0],

        "carrier": row[1],

        "cargo": row[2],

        "priority": row[3],

        "assigned_bay":
            bays[0],

        "assigned_crew":
            crews[0],

        "entry_status":
            "APPROVED"
    }

import random


@app.get("/assign-yard/{plate}")
def assign_yard(plate: str):

    cursor.execute(
        """
        SELECT
            plate_number,
            carrier,
            cargo_type,
            priority,
            status
        FROM vehicle_registry
        WHERE plate_number=%s
        """,
        (plate,)
    )
    

    vehicle = cursor.fetchone()

    if not vehicle:

        return {

            "approved": False,

            "message":
                "Unknown Vehicle"
        }

    bays = [
        "Bay 1",
        "Bay 2",
        "Bay 3",
        "Bay 4"
    ]

    crews = [
        "Crew Alpha",
        "Crew Bravo",
        "Crew Charlie",
        "Crew Delta"
    ]

    assigned_bay = random.choice(
        bays
    )

    assigned_crew = random.choice(
        crews
    )

    cursor.execute(
        """
        INSERT INTO yard_assignments
        (
            plate_number,
            assigned_bay,
            assigned_crew,
            approval_status
        )
        VALUES (%s,%s,%s,%s)
        """,
        (
            plate,
            assigned_bay,
            assigned_crew,
            "APPROVED"
        )
    )
    conn.commit()

    return {

        "approved": True,

        "plate":
            vehicle[0],

        "carrier":
            vehicle[1],

        "cargo":
            vehicle[2],

        "priority":
            vehicle[3],

        "assigned_bay":
            assigned_bay,

        "assigned_crew":
            assigned_crew,

        "entry_status":
            "APPROVED"
    }

@app.get("/simulate-gate")
def simulate_gate():

    detected_plate = "TN09AB1234"

    auto_assign_vehicle(
        detected_plate
    )

    return {

        "plate":
            detected_plate,

        "status":
            "AUTO APPROVED"
    }
import traceback
@app.get("/process-ocr/{plate}")
async def process_ocr(plate: str):

    global LATEST_GATE_EVENT

    plate = (
        plate
        .replace(" ", "")
        .upper()
    )

    success = auto_assign_vehicle(plate)

    if not success:

        return {
            "approved": False,
            "message": "Vehicle Not Registered"
        }

    cursor.execute(
        """
        SELECT
            assigned_bay,
            assigned_crew
        FROM yard_assignments
        WHERE plate_number=%s
        ORDER BY id DESC
        LIMIT 1
        """,
        (plate,)
    )

    assignment = cursor.fetchone()

    assigned_bay = "-"
    assigned_crew = "-"

    if assignment:
        assigned_bay = assignment[0]
        assigned_crew = assignment[1]

    LATEST_GATE_EVENT = {
        "plate": plate,
        "status": "APPROVED",
        "bay": assigned_bay,
        "crew": assigned_crew,
        "time": datetime.now().strftime("%I:%M:%S %p")
    }

    # ==================================
    # WEBSOCKET BROADCAST DISABLED
    # ==================================

    # await broadcast_status({
    #     "event": "TRUCK_APPROVED",
    #     "plate": plate,
    #     "bay": assigned_bay,
    #     "crew": assigned_crew,
    #     "status": "APPROVED",
    #     "time": LATEST_GATE_EVENT["time"]
    # })

    return {
        "approved": True,
        "plate": plate,
        "bay": assigned_bay,
        "crew": assigned_crew,
        "message": "Vehicle Approved Automatically"
    }
@app.get("/gate-entries")
def gate_entries():

    cursor.execute(
        """
        SELECT
            plate_number,
            assigned_bay,
            status,
            entry_time
        FROM gate_entry_log
        ORDER BY entry_time DESC
        LIMIT 20
        """
    )

    rows = cursor.fetchall()

    entries = []

    for row in rows:

        entries.append({

            "plate": row[0],

            "bay": row[1],

            "status": row[2],

            "time": str(row[3])
        })

    return entries

@app.get("/debug-yard")
def debug_yard():

    cursor.execute(
        """
        SELECT *
        FROM yard_assignments
        """
    )

    return {
        "rows": cursor.fetchall()
    }

@app.get("/clear-yard")
def clear_yard():

    cursor.execute(
        "DELETE FROM yard_assignments"
    )

    cursor.execute(
        "DELETE FROM gate_entry_log"
    )

    conn.commit()

    return {
        "message": "cleared"
    }

@app.get("/gate-control")
def gate_control():

    cursor.execute(
        """
       SELECT
    plate_number,
    assigned_bay,
    status,
    entry_time,
    site_id,
    gate_id
FROM gate_entry_log
        ORDER BY entry_time DESC
        LIMIT 20
        """
    )

    rows = cursor.fetchall()

    entries = []

    for row in rows:

       entries.append({

    "plate": row[0],

    "bay": row[1],

    "status": row[2],

    "time": str(row[3]),

    "site_id": row[4],

    "gate_id": row[5]
})

    return {

        "total_entries":
            len(entries),

        "entries":
            entries
    }
@app.get("/test-live-event")
async def test_live_event():

    await broadcast_status({

        "event": "TRUCK_APPROVED",

        "plate": "TN09AB1234",

        "bay": "Bay 1",

        "crew": "Crew Alpha",

        "status": "APPROVED",

        "time": datetime.now().strftime(
            "%I:%M:%S %p"
        )
    })

    return {

        "message":
            "Live Event Sent"
    }

@app.get("/gate-live")
def gate_live():

    global LATEST_GATE_EVENT

    return LATEST_GATE_EVENT
from fastapi.responses import StreamingResponse

@app.get("/gate-camera-feed")
def gate_camera_feed():

    return StreamingResponse(
        generate_gate_frames(),
        media_type=
        "multipart/x-mixed-replace; boundary=frame"
    )

@app.get("/users")
def get_users():

    cursor.execute(
        "SELECT * FROM users"
    )

    rows = cursor.fetchall()

    return {
        "users": rows
    }

@app.get("/prediction")
def prediction():

    rows = get_vehicle_history()

    if not rows:
        latest = 0
    else:
        latest = rows[0][1]

    prediction = model.predict([[latest]])

    prediction_label = label_encoder.inverse_transform(
        prediction
    )[0]

    return {
        "prediction": prediction_label
    }

@app.get("/ai-advisor")
def ai_advisor():

    from lstm_forecast import predict_traffic

    predicted = predict_traffic()

    if predicted <= 5:

        risk_score = 20

        recommendation = "Normal Operations"

        reason = "Forecast traffic remains stable"

        expected_outcome = (
            "No congestion expected"
        )

    elif predicted <= 10:

        risk_score = 55

        recommendation = (
            "Monitor Bay-2"
        )

        reason = (
            "Traffic forecast increasing"
        )

        expected_outcome = (
            "Prevent congestion buildup"
        )

    else:

        risk_score = 85

        recommendation = (
            "Open Additional Bay"
        )

        reason = (
            "High congestion predicted"
        )

        expected_outcome = (
            "Reduce waiting time"
        )

    return {
        "risk_score": risk_score,
        "recommendation": recommendation,
        "reason": reason,
        "expected_outcome": expected_outcome,
        "predicted_vehicles": predicted
    }

@app.get("/fleet-insights")
def fleet_insights():

    global CURRENT_STATE

    latest = CURRENT_STATE

    vehicles = latest["vehicles"]

    try:

        forecast = int(
            FLEET_MODEL.predict([[
                latest["vehicles"],
                latest["utilization"],
                latest["waiting_time"],
                latest["fuel_loss"],
                latest["co2"]
            ]])[0]
        )

        forecast = max(
            0,
            min(forecast, 35)
        )

    except Exception as e:

        print(
            f"Forecast Error: {e}"
        )

        forecast = vehicles

    if forecast > 25:

        risk = "HIGH"

        recommendation = (
            "Open Additional Bay Immediately"
        )

        confidence = 94

    elif forecast > 15:

        risk = "MEDIUM"

        recommendation = (
            "Monitor Traffic Flow and Prepare Overflow Zone"
        )

        confidence = 89

    else:

        risk = "LOW"

        recommendation = (
            "Maintain Current Operations"
        )

        confidence = 96

    return {

        "forecast":
            forecast,

        "risk":
            risk,

        "recommendation":
            recommendation,

        "confidence":
            confidence,

        "current_vehicles":
            vehicles,

        "current_congestion":
            latest["congestion"],

        "utilization":
            latest["utilization"],

        "waiting_time":
            latest["waiting_time"]
    }
@app.get("/fleet-analytics")
def fleet_analytics():

    if not SIMULATION_HISTORY:
        generate_simulation()

    recent = SIMULATION_HISTORY[-20:]

    vehicles = [
        x["vehicles"]
        for x in recent
    ]

    peak = max(vehicles)

    average = round(
        sum(vehicles) /
        len(vehicles),
        1
    )

    forecast = round(
        average + 2
    )

    return {

        "peak":
            peak,

        "average":
            average,

        "forecast":
            forecast
    }

@app.get("/impact")
def impact():

    global CURRENT_STATE

    vehicles = CURRENT_STATE["vehicles"]

    utilization = CURRENT_STATE["utilization"]

    congestion = CURRENT_STATE["congestion"]

    waiting_time = CURRENT_STATE["waiting_time"]

    fuel_loss = CURRENT_STATE["fuel_loss"]

    co2 = CURRENT_STATE["co2"]

    # Convert waiting time to dwell hours
    dwell = round(
        waiting_time / 10,
        1
    )

    # Business calculations
    waiting_cost = round(
        vehicles * dwell * 1200,
        2
    )

    throughput = round(
        100 - utilization,
        1
    )

    if congestion == "HIGH":

        revenue_risk = 250000

    elif congestion == "MEDIUM":

        revenue_risk = 100000

    else:

        revenue_risk = 25000

    if dwell > 4:

        sla_risk = "HIGH"

    elif dwell > 2:

        sla_risk = "MEDIUM"

    else:

        sla_risk = "LOW"

    return {

        "vehicles":
            vehicles,

        "waiting_cost":
            waiting_cost,

        "fuel_loss":
            fuel_loss,

        "co2":
            co2,

        "revenue_risk":
            revenue_risk,

        "throughput":
            throughput,

        "sla_risk":
            sla_risk,

        "congestion":
            congestion,

        "utilization":
            utilization,

        "average_dwell":
            dwell
    }

@app.get("/executive-metrics")
def executive_metrics():

    if not SIMULATION_HISTORY:
        generate_simulation()

    recent = SIMULATION_HISTORY[-20:]

    avg_waiting = round(
        sum(
            x["waiting_time"]
            for x in recent
        ) / len(recent),
        1
    )

    avg_co2 = round(
        sum(
            x["co2"]
            for x in recent
        ) / len(recent),
        1
    )

    avg_vehicles = round(
        sum(
            x["vehicles"]
            for x in recent
        ) / len(recent),
        1
    )

    revenue_impact = int(
        avg_vehicles * 1200
    )

    return {

        "revenue_impact":
            revenue_impact,

        "avg_waiting":
            avg_waiting,

        "co2":
            avg_co2
    }
@app.get("/dashboard")
def dashboard():

    global CURRENT_STATE

    return {

        "active_vehicles":
            CURRENT_STATE["vehicles"],

        "occupied_slots":
            CURRENT_STATE["vehicles"],

        "free_slots":
            35 - CURRENT_STATE["vehicles"],

        "utilization":
            CURRENT_STATE["utilization"],

        "congestion":
            CURRENT_STATE["congestion"],

        "waiting_time":
            CURRENT_STATE["waiting_time"],

        "fuel_loss":
            CURRENT_STATE["fuel_loss"],

        "co2":
            CURRENT_STATE["co2"]
    }

@app.get("/digital-twin")
def digital_twin():

    global CURRENT_STATE

    vehicles = CURRENT_STATE["vehicles"]

    bays = []

    occupied = min(
        vehicles,
        6
    )

    for i in range(6):

        if i < occupied:

            status = random.choice([
                "Occupied",
                "Delayed"
            ])

            truck = (
                f"TRK-{random.randint(1000,9999)}"
            )

        else:

            status = "Available"

            truck = "-"

        bays.append({

            "id":
                f"Bay {i+1:02}",

            "status":
                status,

            "truck":
                truck
        })

    return {

        "vehicles":
            vehicles,

        "utilization":
            CURRENT_STATE["utilization"],

        "congestion":
            CURRENT_STATE["congestion"],

        "bays":
            bays
    } 

@app.get("/simulation")
def simulation():

    global CURRENT_STATE

    vehicles = CURRENT_STATE["vehicles"]

    savings = vehicles * 1200

    return {

        "scenario_a": {

            "action":
                "Open Additional Bay",

            "waiting_reduction":
                35,

            "fuel_reduction":
                22,

            "saving":
                savings
        },

        "scenario_b": {

            "title":
                "Current Layout",

            "waiting_increase":
                18,

            "fuel_increase":
                12,

            "revenue_risk":
                savings * 2,

            "risk":
                CURRENT_STATE["congestion"]
        }
    }
from datetime import datetime, timedelta
import random

@app.get("/vehicle-trend")
def vehicle_trend():

    return [

        {
            "time":
                x["timestamp"],

            "vehicles":
                x["vehicles"]
        }

        for x in SIMULATION_HISTORY[-24:]
    ]



@app.get("/sustainability")
def sustainability():

    global CURRENT_STATE

    vehicles = CURRENT_STATE["vehicles"]

    idle_hours = round(
        CURRENT_STATE["waiting_time"] / 10,
        1
    )

    fuel_waste = round(
        vehicles * idle_hours * 1.8,
        2
    )

    co2 = round(
        fuel_waste * 2.68,
        2
    )

    monthly_emissions = round(
        co2 * 30,
        2
    )

    trees_required = round(
        monthly_emissions / 21,
        1
    )

    if co2 < 100:
        esg_status = "GOOD"
    elif co2 < 200:
        esg_status = "WARNING"
    else:
        esg_status = "CRITICAL"

    return {

        "vehicles":
            vehicles,

        "idle_hours":
            idle_hours,

        "fuel_waste":
            fuel_waste,

        "co2":
            co2,

        "monthly_emissions":
            monthly_emissions,

        "trees_required":
            trees_required,

        "esg_status":
            esg_status
    }

@app.get("/current-state")
def current_state():

    return CURRENT_STATE

@app.get("/test-ws")
async def test_ws():

    data = {
        "message":
            "Hello Dashboard",
        "vehicles": 12,
        "congestion": "HIGH"
    }

    await broadcast_status(data)

    return {
        "status": "sent",
        "data": data
    }
@app.get("/report")
def report():

    rows = get_vehicle_history()

    filename = "fleet_report.csv"

    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Time",
            "Vehicle Count"
        ])

        for row in rows:
            writer.writerow([
                row[0].strftime("%H:%M:%S"),
                row[1]
            ])

    return FileResponse(
        filename,
        media_type="text/csv",
        filename="fleet_report.csv"
    )

@app.post("/detect-video")
async def detect_video_api(
    file: UploadFile = File(...)
):

    os.makedirs(
        "uploads",
        exist_ok=True
    )

    video_path = (
        f"uploads/{file.filename}"
    )

    with open(
        video_path,
        "wb"
    ) as buffer:

        buffer.write(
            await file.read()
        )

    result = detect_video(
        video_path
    )

    active_vehicles = (
        result["active_vehicles"]
    )

    if active_vehicles > 20:

        congestion = "HIGH"

    elif active_vehicles > 10:

        congestion = "MEDIUM"

    else:

        congestion = "LOW"

    return {

        "active_vehicles":
            result["active_vehicles"],

        "unique_vehicles":
            result["unique_vehicles"],

        "average_dwell":
            result["average_dwell"],

        "max_dwell":
            result["max_dwell"],

        "occupied_slots":
            result["occupied_slots"],

        "free_slots":
            result["free_slots"],

        "utilization":
            result["utilization"],

        "congestion":
            congestion
    }

@app.get("/yard-digital-twin")
def yard_digital_twin():

    return {

        "total_bays": 10,

        "occupied": 5,

        "available": 3,

        "delayed": 1,

        "maintenance": 1,

        "bays": [

            {
                "id": "Bay 01",
                "status": "Occupied",
                "truck": "TRK-4012"
            },

            {
                "id": "Bay 02",
                "status": "Available",
                "truck": None
            },

            {
                "id": "Bay 03",
                "status": "Occupied",
                "truck": "TRK-2271"
            }

        ]
    }

@app.get("/yard-manager")
def yard_manager():

    global CURRENT_STATE

    vehicles = CURRENT_STATE["vehicles"]

    utilization = CURRENT_STATE["utilization"]

    congestion = CURRENT_STATE["congestion"]

    available_bays = max(
        0,
        6 - round(vehicles / 5)
    )

    waiting_queue = max(
        0,
        vehicles - 18
    )

    crews_available = max(
        1,
        5 - waiting_queue // 3
    )

    dwell_time = round(
        CURRENT_STATE["waiting_time"] / 2,
        1
    )

    if congestion == "HIGH":

        recommendation = (
            "Open Bay 04 Immediately"
        )

        congestion_eta = "10 min"

        throughput_gain = 18

    elif congestion == "MEDIUM":

        recommendation = (
            "Prepare Overflow Zone"
        )

        congestion_eta = "25 min"

        throughput_gain = 10

    else:

        recommendation = (
            "Maintain Current Operations"
        )

        congestion_eta = "60+ min"

        throughput_gain = 3

    recommendations = []

    count = min(
        max(vehicles // 4, 2),
        6
    )

    for i in range(count):

        recommendations.append({

            "priority":
                f"P{i}",

            "vehicle":
                f"TRK-{random.randint(1000,9999)}",

            "cargo":
                random.choice([
                    "Pharma",
                    "Retail",
                    "Food",
                    "Electronics"
                ]),

            "bay":
                f"Bay {random.randint(1,6):02}",

            "confidence":
                random.randint(82,98),

            "handler":
                random.choice([
                    "Crew Alpha",
                    "Crew Bravo",
                    "Crew Delta"
                ]),

            "eta":
                f"{random.randint(5,20)}m"
        })

    # ==========================
    # APPROVED VEHICLES (ANPR)
    # ==========================

    cursor.execute(
        """
        SELECT
            plate_number,
            assigned_bay,
            assigned_crew,
            approval_status
        FROM yard_assignments
        ORDER BY created_at DESC
        LIMIT 10
        """
    )

    rows = cursor.fetchall()

    approved_vehicles = []

    for row in rows:

        approved_vehicles.append({

            "plate": row[0],

            "bay": row[1],

            "crew": row[2],

            "status": row[3]
        })

    return {

        "vehicles":
            vehicles,

        "utilization":
            utilization,

        "congestion":
            congestion,

        "waiting_queue":
            waiting_queue,

        "available_bays":
            available_bays,

        "crews_available":
            crews_available,

        "avg_dwell":
            dwell_time,

        "predicted_congestion":
            congestion_eta,

        "recommendation":
            recommendation,

        "throughput_gain":
            throughput_gain,

        "recommendations":
            recommendations,

        # ANPR + AI Yard Manager

        "approved_today":
            len(approved_vehicles),

        "approved_vehicles":
            approved_vehicles
    }

@app.get("/congestion-prediction")
def congestion_prediction():

    forecast = fleet_insights()["forecast"]

    if forecast > 25:

        congestion = "HIGH"

    elif forecast > 15:

        congestion = "MEDIUM"

    else:

        congestion = "LOW"

    return {

        "forecast_vehicles":
            forecast,

        "predicted_congestion":
            congestion
    }

@app.get("/drivers")
def drivers():

    return {

        "drivers": [

            {

                "vehicle": "TRK-4012",

                "driver": "M. Joshi",

                "carrier": "DHL",

                "gate_in": "12:22"

            },

            {

                "vehicle": "TRK-2271",

                "driver": "H. Patel",

                "carrier": "BlueDart",

                "gate_in": "12:31"

            }

        ]
    }

@app.get("/health")
def system_health():

    cpu = psutil.cpu_percent(interval=0.5)

    memory = psutil.virtual_memory()

    disk = shutil.disk_usage("/")

    uptime_seconds = int(time.time() - BOOT_TIME)

    hours = uptime_seconds // 3600
    minutes = (uptime_seconds % 3600) // 60

    return {

        # Machine Metrics

        "cpu": round(cpu, 1),

        "memory": round(memory.percent, 1),

        "disk_used": round(disk.used / (1024**3), 1),

        "disk_total": round(disk.total / (1024**3), 1),

        "storage":
            f"{round(disk.used/(1024**3),1)} GB / {round(disk.total/(1024**3),1)} GB",

        "uptime":
            f"{hours}h {minutes}m",

        # AI Models

        "yolo_status": "HEALTHY",

        "xgboost_status": "HEALTHY",

        # Infrastructure

        "camera_mesh": "12/14 Online",

        "uplink": "850 Mbps"

    }


@app.get("/ready")
def ready():

    db_status = "connected"

    camera_status = "active"

    model_status = "loaded"

    try:

        cursor.execute(
            "SELECT 1"
        )

    except Exception:

        db_status = "disconnected"

    return {

        "database":
            db_status,

        "camera":
            camera_status,

        "model":
            model_status,

        "ready":
            db_status == "connected"
    }

@app.get("/forecast")
def forecast():

    predicted = predict_traffic()

    if predicted > 10:

        risk = "HIGH"

    elif predicted > 5:

        risk = "MEDIUM"

    else:

        risk = "LOW"

    return {

        "predicted_vehicles":
            predicted,

        "future_risk":
            risk,

        "forecast_window":
            "1 Hour"
    }

import psutil
import time

START_TIME = time.time()

@app.get("/health")
def health():

    uptime_hours = round(
        (time.time() - START_TIME) / 3600,
        2
    )

    return {

        "inference": "HEALTHY",

        "storage": "HEALTHY",

        "network": "HEALTHY",

        "cpu":
            psutil.cpu_percent(),

        "memory":
            psutil.virtual_memory().percent,

        "uptime_hours":
            uptime_hours
    }


from fastapi import WebSocket, WebSocketDisconnect
import asyncio

clients = []
"""
@app.websocket("/ws")
async def websocket_endpoint(
    websocket: WebSocket
):

    await websocket.accept()

    clients.append(websocket)

    print(
        f"✅ Client Connected: {len(clients)}"
    )

    try:

        while True:

            # Keep connection alive
             await asyncio.sleep(1)

    except WebSocketDisconnect:

        print("🔌 Client Disconnected")

    except Exception as e:

        print(
            f"❌ WebSocket Error: {e}"
        )

    finally:

        if websocket in clients:
            clients.remove(websocket)

        print(
            f"Remaining Clients: {len(clients)}"
        )
        """

        