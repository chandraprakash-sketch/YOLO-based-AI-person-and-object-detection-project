# 🎯 YOLOv8 Real-Time Person & Object Detection System

## 🚀 Overview

This project implements a **real-time computer vision system** using **YOLOv8 (Ultralytics)** and **OpenCV** to detect and classify **people and objects from a live webcam feed**.

The system is optimized for **fast inference, low latency, and smooth visualization**, making it suitable for **surveillance, smart monitoring, and embedded AI applications**.

---

## 🎯 Key Features

* 🎥 **Real-Time Webcam Detection**
* 🧠 **YOLOv8 Deep Learning Model (yolov8s)**
* 👤 **Person Detection with Counting**
* 📦 **Generic Object Detection**
* ⚡ **Performance Optimization Techniques**

  * Frame Skipping
  * Camera Warmup
  * Reduced Resolution (640x480)
  * Buffer Control
* 🎨 **Color-Coded Bounding Boxes**

  * Green → Person
  * Blue → Objects
* 📊 **Live Count Display (People & Objects)**

---

## 🧠 How It Works

### 1. Model Loading

* Uses pretrained **YOLOv8s model**
* Balances speed and accuracy

### 2. Frame Capture Optimization

* DirectShow backend for faster camera startup
* Buffer size minimized to reduce lag

### 3. Detection Pipeline

* Every Nth frame processed (**FRAME_SKIP optimization**)
* YOLO predicts bounding boxes, classes, and confidence

### 4. Filtering Logic

* Minimum object size threshold (**noise reduction**)
* Separate confidence thresholds:

  * Person → 0.55
  * Objects → 0.45

### 5. Visualization

* Bounding boxes drawn on frame
* Labels applied (Person / Object)
* Real-time counters displayed

---

## ⚙️ Tech Stack

* **Python 3**
* **OpenCV (cv2)**
* **Ultralytics YOLOv8**
* **NumPy (implicit dependency)**

---

## 📂 Project Structure

```
📦 YOLO-Object-Detection
 ┣ 📜 yolo.py
 ┣ 📜 yolov8s.pt
 ┣ 📜 requirements.txt
 ┗ 📜 README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/your-username/yolo-object-detection.git
cd yolo-object-detection
```

### 2. Install Dependencies

```bash
pip install ultralytics opencv-python
```

### 3. Download Model (if not included)

```bash
# Automatically downloads on first run OR
# manually place yolov8s.pt in project folder
```

### 4. Run the Application

```bash
python yolo.py
```

---

## 📊 Configuration Parameters

| Parameter   | Description                               |
| ----------- | ----------------------------------------- |
| PERSON_CONF | Confidence threshold for person detection |
| OBJECT_CONF | Confidence threshold for objects          |
| MIN_AREA    | Minimum bounding box area filter          |
| FRAME_SKIP  | Skip frames for performance               |

---

## ⚡ Performance Optimizations

* ✅ Camera warm-up for instant start
* ✅ Frame skipping to reduce computation
* ✅ Reduced resolution for faster inference
* ✅ Buffer size control to avoid delay

---

## 📸 Output Preview

* Real-time webcam feed
* Bounding boxes around detected objects
* Live count of:

  * People 👤
  * Objects 📦

---

## 🧠 Use Cases

* Smart Surveillance Systems
* Crowd Monitoring
* Industrial Object Tracking
* Retail Analytics
* AI-based Security Systems

---

## 🚀 Future Enhancements

* 🎯 Object-specific classification (car, phone, etc.)
* 🤖 Custom-trained YOLO model
* 📡 IoT integration (alerts & notifications)
* 📊 Data logging & analytics dashboard
* 🌐 Web-based live streaming interface

---

## 👨‍💻 Author

**Chandra Prakash**

---

## ⭐ Contribution

Contributions are welcome! Feel free to fork and improve.

---

## 📜 License

This project is open-source under the MIT License.
