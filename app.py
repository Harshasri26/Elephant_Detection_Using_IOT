from flask import Flask, render_template, request
from ultralytics import YOLO
import os
import cv2
import requests
from datetime import datetime

app = Flask(__name__)

# Load YOLO model
model = YOLO("yolov8n.pt")

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# 🔔 TELEGRAM ALERT FUNCTION
def send_alert(camera_name="Camera-1"):
    bot_token = "8788809927:AAH59e7MOSjBugoCnV5R-ldBe2AQCGthLV8"
    chat_id = "7693025521"   # Your chat ID

    current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    message = f"""
🚨 WILDLIFE ALERT 🚨

Elephant detected from {camera_name}

Time: {current_time}
Location: Forest Surveillance Zone

Immediate attention required!
"""

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

    data = {
        "chat_id": chat_id,
        "text": message
    }

    requests.post(url, data=data)


@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    video_filename = None

    if request.method == "POST":
        file = request.files["video"]

        if file:
            video_path = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(video_path)
            video_filename = file.filename

            detected = detect_elephant(video_path)

            if detected:
                message = "✅ Elephant Detected!"
                send_alert("Camera-1")  # 🔔 Send alert here
            else:
                message = "❌ Elephant Not Detected."

    return render_template("index.html", message=message, video_filename=video_filename)


def detect_elephant(video_path):
    cap = cv2.VideoCapture(video_path)

    frame_count = 0
    max_frames = 15   # fast detection

    while cap.isOpened() and frame_count < max_frames:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1

        # Process every 3rd frame
        if frame_count % 3 != 0:
            continue

        frame = cv2.resize(frame, (640, 480))

        results = model(frame, imgsz=640, conf=0.5)

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                cls_name = model.names[cls]
                confidence = float(box.conf[0])

                print("Detected:", cls_name, "Confidence:", confidence)

                if cls_name == "elephant" and confidence > 0.5:
                    cap.release()
                    return True

    cap.release()
    return False


if __name__ == "__main__":
    app.run(debug=True)