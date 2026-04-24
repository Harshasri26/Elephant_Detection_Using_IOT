import os
import time
import threading
import serial
import cv2
import requests
from flask import Flask, render_template, request, Response
from ultralytics import YOLO

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

BOT_TOKEN = "8788809927:AAH59e7MOSjBugoCnV5R-ldBe2AQCGthLV8"
CHAT_ID = "7693025521"

def send_telegram(message):
    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        requests.post(url, data={"chat_id": CHAT_ID, "text": message})
    except Exception as e:
        print("Telegram Error:", e)

model = YOLO("yolov8n.pt")

latest_image = None
latest_status = "🟢 No Motion"
pir_value = "0"
try:
    arduino = serial.Serial('COM9', 9600, timeout=1)
    time.sleep(2)
    print("✅ Arduino Connected")
except Exception as e:
    arduino = None
    print("❌ Arduino Not Connected:", e)
camera = cv2.VideoCapture(0)
def generate_frames():
    while True:
        success, frame = camera.read()
        if not success:
            continue

        _, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

def detect_elephant_frame(frame):
    results = model(frame)

    for r in results:
        for box in r.boxes:
            label = model.names[int(box.cls[0])]
            print("Detected:", label)

            if label == "elephant":
                return True
    return False

def monitor_pir():
    global latest_status, pir_value

    print("🔥 PIR monitoring started...")

    last_val = None

    while True:
        try:
            if arduino and arduino.in_waiting > 0:

                raw = arduino.readline()
                print("RAW:", raw)   # DEBUG

                val = raw.decode('utf-8', errors='ignore').strip()

                if val not in ["0", "1"]:
                    continue

                pir_value = val

                # print only when changed
                if val != last_val:
                    print("✅ PIR VALUE:", val)
                    last_val = val

                if val == "1":
                    print("📸 Motion detected → Camera capturing...")
                    latest_status = "📸 Capturing..."

                    success, frame = camera.read()

                    if success:
                        detected = detect_elephant_frame(frame)

                        if detected:
                            print("🐘 Elephant detected!")
                            latest_status = "🐘 Elephant Detected!"
                            send_telegram("🚨 Elephant Detected! via PIR sensor")
                        else:
                            print("❌ No elephant")
                            latest_status = "❌ No Elephant"

                    time.sleep(2)

                else:
                    latest_status = "🟢 No Motion"

        except Exception as e:
            print("Error:", e)

        time.sleep(0.2)

@app.route("/", methods=["GET", "POST"])
def index():
    return render_template(
        "index.html",
        live_status=latest_status,
        pir_value=pir_value
    )

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == "__main__":
    threading.Thread(target=monitor_pir, daemon=True).start()
    app.run(debug=False)