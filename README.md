# Vision-Based Pick-and-Place Robotic Arm

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)
![Arduino](https://img.shields.io/badge/Arduino-Uno-00979D.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

A vision-guided robotic arm that automatically detects colored objects using computer vision and performs pick-and-place operations using an Arduino Uno and a 3-DOF robotic arm. The system combines OpenCV-based image processing with embedded control to demonstrate an affordable industrial automation solution.

---

## 📌 Features

- 🎯 Real-time color-based object detection
- 🤖 Automatic 3-DOF robotic arm control
- 📷 USB camera-based computer vision
- 🔗 Serial communication between Python and Arduino
- ⚡ Fast object sorting with sub-second response
- 💰 Low-cost automation prototype for education and research

---

## 🛠 Hardware Used

- Arduino Uno
- USB Camera / Arduino Compatible Camera
- 3-DOF Robotic Arm
- SG90 Servo Motors
- Breadboard
- Jumper Wires
- External Power Supply

---

## 💻 Software Used

- Python
- OpenCV
- Arduino IDE
- Embedded C++
- PySerial
- VS Code

---

## 📂 Project Structure

```text
Vision-Based-Pick-and-Place-Robotic-Arm/

├── Arduino_Code/
│   └── robotic_arm_controller.ino
│
├── Python/
│   ├── main.py
│   ├── color_detection.py
│   └── serial_controller.py
│
├── images/
│   └── .gitkeep
│
├── docs/
│   └── .gitkeep
│
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

## ⚙ System Workflow

```
Camera
   │
   ▼
Capture Video Frame
   │
   ▼
Detect Colored Object (OpenCV)
   │
   ▼
Identify Object Position
   │
   ▼
Send Command via Serial
   │
   ▼
Arduino Uno
   │
   ▼
Move Servo Motors
   │
   ▼
Pick Object
   │
   ▼
Place Object
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Vision-Based-Pick-and-Place-Robotic-Arm.git
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Upload the Arduino sketch

Open

```
Arduino_Code/robotic_arm_controller.ino
```

using Arduino IDE and upload it to the Arduino Uno.

### Run the Python application

```bash
python Python/main.py
```

---

## 🎯 Applications

- Industrial Pick-and-Place
- Material Handling
- Smart Manufacturing
- Robotics Education
- Automation Research

---

## 🔮 Future Improvements

- YOLO-based object detection
- Shape recognition
- Conveyor belt integration
- AI-based grasp planning
- ROS 2 integration

---

## 📄 License

This project is licensed under the MIT License.