from ultralytics import YOLO
import cv2
import os

# Load model once
model = YOLO("yolov8n.pt")

CAR_CLASS = 2
BUS_CLASS = 5
TRUCK_CLASS = 7


def detect_vehicles(image_path):

    results = model(
        image_path,
        conf=0.4
    )

    os.makedirs(
        "detections",
        exist_ok=True
    )

    annotated_frame = results[0].plot()

    output_path = (
        "detections/latest_detection.jpg"
    )

    cv2.imwrite(
        output_path,
        annotated_frame
    )

    cars = 0
    buses = 0
    trucks = 0

    detected_objects = []

    for result in results:

        for box in result.boxes:

            cls = int(box.cls[0])

            confidence = float(
                box.conf[0]
            )

            x1, y1, x2, y2 = (
                box.xyxy[0]
                .cpu()
                .numpy()
            )

            if cls == CAR_CLASS:

                cars += 1

                detected_objects.append({
                    "type": "car",
                    "confidence":
                        round(confidence, 2),
                    "bbox":
                        [
                            int(x1),
                            int(y1),
                            int(x2),
                            int(y2)
                        ]
                })

            elif cls == BUS_CLASS:

                buses += 1

                detected_objects.append({
                    "type": "bus",
                    "confidence":
                        round(confidence, 2),
                    "bbox":
                        [
                            int(x1),
                            int(y1),
                            int(x2),
                            int(y2)
                        ]
                })

            elif cls == TRUCK_CLASS:

                trucks += 1

                detected_objects.append({
                    "type": "truck",
                    "confidence":
                        round(confidence, 2),
                    "bbox":
                        [
                            int(x1),
                            int(y1),
                            int(x2),
                            int(y2)
                        ]
                })

    total_vehicles = (
        cars +
        buses +
        trucks
    )

    return {
        "vehicles": total_vehicles,
        "cars": cars,
        "buses": buses,
        "trucks": trucks,
        "detections": detected_objects
    }