import cv2
import time
from ultralytics import YOLO

# Load YOLO model once
model = YOLO("yolov8m.pt")

# Shared live stats
LATEST_VEHICLE_STATS = {

    "active_vehicles": 0,
    "unique_vehicles": 0,
    "average_dwell": 0,
    "max_dwell": 0,
    "occupied_slots": 0,
    "free_slots": 35,
    "utilization": 0,
    "congestion": "LOW"
}

# Store vehicle entry times
vehicle_entry_times = {}


def generate_frames():

    cap = cv2.VideoCapture(
        r"C:\Users\artwi\Desktop\edge-fleet-intelligence\edge-fleet-intelligence\backend\uploads\truck_yard.mp4.mp4"
    )

    TOTAL_SLOTS = 35

    unique_vehicles = set()

    while True:

        success, frame = cap.read()

        # Restart video automatically
        if not success:

            cap.set(
                cv2.CAP_PROP_POS_FRAMES,
                0
            )

            continue

        results = model.track(
            frame,
            persist=True,
            conf=0.35,
            verbose=False
        )

        visible_vehicles = 0

        try:

            boxes = results[0].boxes

            if (
                boxes is not None
                and boxes.id is not None
            ):

                ids = (
                    boxes.id
                    .cpu()
                    .tolist()
                )

                classes = (
                    boxes.cls
                    .cpu()
                    .tolist()
                )

                for track_id, cls in zip(
                    ids,
                    classes
                ):

                    track_id = int(track_id)
                    cls = int(cls)

                    # Vehicle classes
                    # 2 = car
                    # 5 = bus
                    # 7 = truck

                    if cls not in [2, 5, 7]:
                        continue

                    visible_vehicles += 1

                    unique_vehicles.add(
                        track_id
                    )

                    if (
                        track_id
                        not in vehicle_entry_times
                    ):

                        vehicle_entry_times[
                            track_id
                        ] = time.time()

        except Exception:

            pass

        # ------------------------
        # DWELL CALCULATIONS
        # ------------------------

        dwell_times = []

        for track_id in unique_vehicles:

            if (
                track_id
                in vehicle_entry_times
            ):

                dwell = (
                    time.time()
                    -
                    vehicle_entry_times[
                        track_id
                    ]
                )

                dwell_times.append(
                    dwell
                )

        average_dwell = round(
            (
                sum(dwell_times)
                /
                len(dwell_times)
            )
            if dwell_times
            else 0,
            2
        )

        max_dwell = round(
            max(dwell_times)
            if dwell_times
            else 0,
            2
        )

        # ------------------------
        # YARD METRICS
        # ------------------------

        occupied_slots = min(
            visible_vehicles,
            TOTAL_SLOTS
        )

        free_slots = (
            TOTAL_SLOTS
            - occupied_slots
        )

        utilization = round(
            occupied_slots
            /
            TOTAL_SLOTS
            * 100,
            1
        )

        if utilization > 75:

            congestion = "HIGH"

        elif utilization > 45:

            congestion = "MEDIUM"

        else:

            congestion = "LOW"

        # ------------------------
        # UPDATE LIVE STATS
        # ------------------------

        LATEST_VEHICLE_STATS[
            "active_vehicles"
        ] = visible_vehicles

        LATEST_VEHICLE_STATS[
            "unique_vehicles"
        ] = len(
            unique_vehicles
        )

        LATEST_VEHICLE_STATS[
            "average_dwell"
        ] = average_dwell

        LATEST_VEHICLE_STATS[
            "max_dwell"
        ] = max_dwell

        LATEST_VEHICLE_STATS[
            "occupied_slots"
        ] = occupied_slots

        LATEST_VEHICLE_STATS[
            "free_slots"
        ] = free_slots

        LATEST_VEHICLE_STATS[
            "utilization"
        ] = utilization

        LATEST_VEHICLE_STATS[
            "congestion"
        ] = congestion

        # ------------------------
        # DRAW DETECTIONS
        # ------------------------

        annotated = (
            results[0].plot()
        )

        _, buffer = cv2.imencode(
            ".jpg",
            annotated
        )

        frame_bytes = (
            buffer.tobytes()
        )

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n"
            + frame_bytes +
            b"\r\n"
        )

    cap.release()