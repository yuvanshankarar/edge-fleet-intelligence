import cv2
from ultralytics import YOLO

# Load model once
model = YOLO("yolov8m.pt")


def detect_video(video_path):

    cap = cv2.VideoCapture(video_path)

    fps = cap.get(cv2.CAP_PROP_FPS)

    if fps <= 0:
        fps = 30

    frame_number = 0

    vehicle_tracks = {}

    unique_vehicles = set()

    max_dwell = 0

    max_visible_vehicles = 0

    while True:

        success, frame = cap.read()

        if not success:
            break

        frame_number += 1

        # Process every 3rd frame
        if frame_number % 3 != 0:
            continue

        results = model.track(
            frame,
            persist=True,
            tracker="custom_bytetrack.yaml",
            imgsz=960,
            conf=0.35,
            iou=0.6,
            verbose=False
        )

        visible_vehicles = 0

        for r in results:

            boxes = r.boxes

            if boxes is None or boxes.id is None:
                continue

            ids = boxes.id.cpu().tolist()
            classes = boxes.cls.cpu().tolist()

            for track_id, cls in zip(ids, classes):

                track_id = int(track_id)
                cls = int(cls)

                # Vehicle classes:
                # 2 = car
                # 5 = bus
                # 7 = truck
                if cls not in [2, 5, 7]:
                    continue

                visible_vehicles += 1

                unique_vehicles.add(track_id)

                if track_id not in vehicle_tracks:

                    vehicle_tracks[track_id] = {
                        "entry_frame": frame_number,
                        "last_frame": frame_number
                    }

                vehicle_tracks[track_id]["last_frame"] = frame_number

        max_visible_vehicles = max(
            max_visible_vehicles,
            visible_vehicles
        )

    cap.release()

    dwell_times = []

    for track_data in vehicle_tracks.values():

        dwell = (
            track_data["last_frame"]
            - track_data["entry_frame"]
        ) / fps

        dwell_times.append(dwell)

        max_dwell = max(
            max_dwell,
            dwell
        )

    avg_dwell = (
        sum(dwell_times) / len(dwell_times)
        if dwell_times
        else 0
    )

    # Yard Capacity
    TOTAL_SLOTS = 35

    occupied_slots = min(
        max_visible_vehicles,
        TOTAL_SLOTS
    )

    free_slots = (
        TOTAL_SLOTS
        - occupied_slots
    )

    utilization = round(
        occupied_slots /
        TOTAL_SLOTS * 100,
        1
    )

    return {

        "active_vehicles":
            max_visible_vehicles,

        "unique_vehicles":
            len(unique_vehicles),

        "average_dwell":
            round(avg_dwell, 2),

        "max_dwell":
            round(max_dwell, 2),

        "occupied_slots":
            occupied_slots,

        "free_slots":
            free_slots,

        "utilization":
            utilization
    }