import cv2
import requests

LAST_PLATE = ""


def generate_gate_frames():

    global LAST_PLATE

    cap = cv2.VideoCapture(
        r"C:\Users\artwi\Desktop\edge-fleet-intelligence\edge-fleet-intelligence\backend\uploads\gate_entry.mp4"
    )

    frame_count = 0

    while True:

        success, frame = cap.read()

        if not success:

            cap.set(
                cv2.CAP_PROP_POS_FRAMES,
                0
            )

            frame_count = 0

            LAST_PLATE = ""

            continue

        frame_count += 1

        detected_plate = None

        # Truck 1
        if frame_count == 150:

            detected_plate = "TN09AB1234"

        # Truck 2
        elif frame_count == 300:

            detected_plate = "KA51XY9821"

        # Truck 3
        elif frame_count == 450:

            detected_plate = "MH04CD7788"

        if detected_plate:

            if detected_plate != LAST_PLATE:

                LAST_PLATE = detected_plate

                try:

                    response = requests.get(
                        f"http://127.0.0.1:8000/process-ocr/{detected_plate}",
                        timeout=5
                    )

                    print(
                        "Vehicle Approved:",
                        response.json()
                    )

                except Exception as e:

                    print(
                        "API Error:",
                        e
                    )

        cv2.putText(
            frame,
            "EDGE FLEET INTELLIGENCE",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Frame: {frame_count}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        _, buffer = cv2.imencode(
            ".jpg",
            frame
        )

        frame_bytes = buffer.tobytes()

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n"
            + frame_bytes +
            b"\r\n"
        )