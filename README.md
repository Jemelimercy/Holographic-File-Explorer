# 🖐️ Holographic File Explorer (Spatial UI)
### *Gesture-Controlled Virtual Desktop using Computer Vision*

An advanced Human-Computer Interaction (HCI) project that transforms a standard webcam into a spatial computing interface. By leveraging AI-driven hand tracking, users can manipulate virtual files in real-time, simulating a "Holographic" desktop experience.

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![OpenCV](https://img.shields.io/badge/opencv-%23white.svg?style=for-the-badge&logo=opencv&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-007fba?style=for-the-badge&logo=google&logoColor=white)

---

## 🚀 Key Features
* **Hand Landmark Mapping**: Tracks 21 distinct hand points using a Red Wireframe HUD for high-precision interaction.
* **Intelligent Gesture Recognition**: Differentiates between a "Relaxed Hand" and a "Pinch Grab" using Euclidean distance thresholds.
* **Physics-Based UI**: Objects possess mass-like properties including velocity, momentum, and friction (0.85 decay rate).
* **Collision Detection System**: Real-time monitoring of object-to-trash coordinates ($L2$ Norm distance) to trigger deletion events.
* **High-Fidelity Rendering**: Custom alpha-blending logic ensures icons appear floating and transparent without "white-box" artifacts.

---

## 🛠️ Tech Stack & Requirements
* **Python 3.11**: Primary development language.
* **OpenCV 4.10.0.84**: Real-time video processing and UI rendering.
* **MediaPipe 0.10.14**: Hand-tracking inference engine.
* **NumPy 1.26.4**: Vectorized calculations for object movement.



---

## 📂 Project Architecture
```text
Holographic-Explorer/
├── main.py              # Main Execution Logic & Interaction Engine
├── folder.png           # 4-Channel PNG Icon (Folder)
├── recycle.png          # 4-Channel PNG Icon (Bin)
├── requirements.txt     # Dependency list for environment replication
├── .gitignore           # Version control exclusion rules
└── README.md            # Technical Documentation


💻 Quick Start
Install requirements:
pip install -r requirements.txt

2. Run the app:
python main.py
