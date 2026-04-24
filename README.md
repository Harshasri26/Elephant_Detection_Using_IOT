# 🐘 Elephant Detection Using IoT

An intelligent **IoT-based elephant detection system** that uses a **PIR sensor + camera + YOLOv8 model** to detect elephant movement and send real-time alerts via Telegram.

---

## 🚀 Features

* 📡 PIR sensor detects motion
* 🎥 Camera captures live frames
* 🤖 YOLOv8 model detects elephants
* 📩 Instant Telegram alerts on detection
* 🌐 Live monitoring via Flask web app
* ⚡ Real-time processing with threading

---

## 🏗️ System Architecture

1. PIR Sensor detects motion
2. Arduino sends signal to Python
3. Camera captures frame
4. YOLOv8 processes image
5. If elephant detected → Telegram alert sent
6. Live feed shown on web dashboard

---

## 🛠️ Tech Stack

* Python
* Flask
* OpenCV (`cv2`)
* YOLOv8 (Ultralytics)
* PySerial
* Arduino (PIR Sensor)
* Telegram Bot API

---

## 📂 Project Structure

```
Elephant_Detection_Using_IOT/
│── static/
│   └── uploads/
│── templates/
│   └── index.html
│── app.py
│── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```
git clone https://github.com/Harshasri26/Elephant_Detection_Using_IOT.git
cd Elephant_Detection_Using_IOT
```

---

### 2. Install dependencies

```
pip install flask opencv-python ultralytics pyserial requests
```

---

### 3. Connect Hardware

* Connect Arduino via USB
* Update COM port in code:

```python
arduino = serial.Serial('COM9', 9600)
```

---

### 4. Set Telegram Credentials

Replace with your own:

```python
BOT_TOKEN = "your_bot_token"
CHAT_ID = "your_chat_id"
```

---

## ▶️ Run the Project

```
python app.py
```

Open browser:

```
http://127.0.0.1:5000
```

---

## 📸 How It Works

* When PIR detects motion → camera captures frame
* YOLO checks if an **elephant** is present
* If detected → 🚨 Telegram alert sent
* Live status updates on web dashboard

---

## ⚠️ Important Notes

* Ensure camera is connected (`cv2.VideoCapture(0)`)
* Check correct COM port for Arduino
* Good lighting improves detection accuracy
* Internet required for Telegram alerts

---

## 🔮 Future Improvements

* Add sound alarm / buzzer
* Use night vision camera
* Deploy on Raspberry Pi
* Store detection logs & images
* Improve model accuracy with custom dataset

---

## 👨‍💻 Author

**Harshasri**

---

## 📜 License

This project is for educational and research purposes.
