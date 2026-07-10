import easyocr
import requests

reader = easyocr.Reader(['en'])

results = reader.readtext(
    "plate.jpg.png"
)

for r in results:

    plate = (
        r[1]
        .replace(" ", "")
        .upper()
    )

    print(
        "Detected Plate:",
        plate
    )

    try:

        response = requests.get(
            f"http://localhost:8000/process-ocr/{plate}"
        )

        print(
            "Backend Response:"
        )

        print(
            response.json()
        )

    except Exception as e:

        print(
            "API Error:",
            e
        )