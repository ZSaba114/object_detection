🧠 Object Detection Web App (React + FastAPI + CNN)

This web application automatically detects objects in images using a Deep Learning model (CNN).
Users upload an image through a React interface, which is sent to a FastAPI backend that applies an SSD MobileNet V3 model and returns the annotated image with detected objects.



## 📸 Examples / Screenshots

### Squid Game
![Squid Game](captures/squid_game.png)

### Tunisair
![Tunisair](captures/tunisair.png)

### Traffic Light
![Traffic Light](captures/traffic_light.png)

### Bus
![Bus](captures/bus.png)

### Car
![Car](captures/car.png)



🚀 Technologies Used
🔹 Frontend

React.js

HTML / CSS (animated & responsive UI)

Fetch API

🔹 Backend

FastAPI (Python)

OpenCV (cv2)

Pre-trained model: SSD MobileNet V3

COCO Dataset

🔹 AI / Deep Learning

CNN (Convolutional Neural Network)

Architecture: MobileNetV3 + SSD

Real-time object detection

🧠 Global Architecture
[ React Frontend ]
        |
        |  (Image - FormData)
        v
[ FastAPI Backend ]
        |
        |  OpenCV + CNN (SSD MobileNet V3)
        v
[ Annotated Image with Bounding Boxes ]
        |
        v
[ React - Result Display ]

📸 Features

Image upload

Original image preview

Automatic object detection

Display of detected image with bounding boxes

Modern UI with visual effects

📂 Project Structure
project/
│
├── backend/
│   ├── main.py
│   ├── frozen_inference_graph.pb
│   ├── ssd_mobilenet_v3_large_coco.pbtxt
│   ├── labels.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/ImageUpload.jsx
│   │   ├── styles/ImageUpload.css
│
└── README.md

⚙️ Installation & Execution
🔹 Backend (FastAPI)

Install dependencies:

pip install fastapi uvicorn opencv-python numpy python-multipart


Run the server:

uvicorn main:app --reload


API available at:

http://127.0.0.1:8000

🔹 Frontend (React)
npm install
npm start


Application available at:

http://localhost:3000

🔌 API Endpoint
POST /detect/

Input: Image file (multipart/form-data)

Output: Image with detected objects and bounding boxes

🧠 AI Model Details

CNN (Convolutional Neural Network)

Model: SSD MobileNet V3

Dataset: COCO

Single-shot detection (Single Shot Detector)

📌 Usage Example

Select an image

Click Detect Objects

View:

Original image

Detected image with bounding boxes

🎯 Project Context

This project can be used as:

An AI demonstration project

A Web + Deep Learning application

A foundation for advanced object detection models (e.g. YOLO)

👨‍💻 Author

Saba Zeibi
Software Engineer
AI Project – Object Detection

🔮 Future Improvements

Upgrade to YOLOv8

Video object detection

Cloud deployment

User authentication

Detection analytics & statistics