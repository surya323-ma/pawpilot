<div align="center">

# 🐾 PawPilot

### *Your hand is the controller. The quadruped is alive.*

**Real-time hand-gesture teleoperation for a simulated Unitree Go1 robot dog in MuJoCo.**

![Simulation Only](https://img.shields.io/badge/Mode-Simulation%20Only-111827?style=for-the-badge)
![MuJoCo](https://img.shields.io/badge/Physics-MuJoCo-2563EB?style=for-the-badge)
![MediaPipe](https://img.shields.io/badge/Vision-MediaPipe%20Hands-059669?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.9--3.12-F59E0B?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Web%20UI-Streamlit%201.41.1-EF4444?style=for-the-badge)

---

*No joysticks. No gamepads. No hardware risk.*  
Just a webcam, five fingers, and a physics-driven Unitree Go1 responding to your hand in real time.

</div>

## ✨ Live Demo & HUD

<p align="center">
  <a href="assets/demo.mp4">▶️ Watch full HD demo video (MP4)</a>
</p>

<p align="center">
  <img src="assets/ui-idle.png" alt="PawPilot MuJoCo HUD - Safe Hold State" width="100%" />
</p>

---

## 🎯 Why PawPilot?

- **Natural Human-Robot Interaction:** Hold up fingers to drive locomotion, sit, jump, or halt.
- **Built-in Safety First:** When no hand is detected, the robot drops into **`NO HAND (SAFE HOLD)`** (`LOST conf 0.00`).
- **Full Transparency HUD:** Live joint angles (`FR`, `FL`, `RR`, `RL` — hip, thigh, calf), velocity, body height, tilt, and tracking confidence.
- **Flexible Modes:** Run the webcam + MuJoCo desktop app, pass `--keyboard` without a camera, or use the Streamlit web app.

---

## 🖐️ Gesture Language

| Hand Gesture | Finger Count | Robot Command | Behavior in Simulation |
| :---: | :---: | :--- | :--- |
| ✊ | **0 (Fist)** | **STOP** | Stabilizes stance and halts motion |
| ☝️ | **1 Finger** | **BACK** | Reverse locomotion |
| ✌️ | **2 Fingers** | **SIT** | Lowers body height into a seated pose |
| 🤟 | **3 Fingers** | **JUMP** | Triggers jump sequence with readiness/cooldown tracking |
| 🖐️ | **4–5 Fingers** | **FORWARD** | Forward walking gait |
| 🚫 | **No Hand** | **SAFE HOLD** | Auto-failsafe keeping Go1 steady |

### Keyboard & HUD Controls

- **`V`** — Cycle camera views (`FRONT`, etc.)
- **`P`** — Pause / resume simulation
- **`R`** — Reset robot state
- **`SPACE`** — Emergency stop
- **Mouse drag / scroll** — Orbit and zoom the MuJoCo viewport

---

## Run everything in Anaconda Prompt.

# 1. First-time setup (once, needs internet)

conda create -n pawpilot python=3.11 -y
conda activate pawpilot
cd "C:\Users\surya omar\Downloads\pawpilot"
python -m pip install "numpy<2" "opencv-python<4.12" "opencv-contrib-python<4.12" "mediapipe==0.10.21" "mujoco<4"
python setup_check.py

If you've already done this, skip it.

# 2. Open the project (every time)

conda activate pawpilot
cd "C:\Users\surya omar\Downloads\pawpilot"

# 3. Desktop app (choose one)

python main.py
python main.py --no-cam
python main.py --keyboard

The first uses the webcam, the second starts with the camera off, and the third uses keys: W forward, S back, X sit or stand, J jump, F stop.

# 4. Web app

python -m pip install streamlit==1.41.1
streamlit run web.py

Then open http://localhost:8501. Press Ctrl+C to stop it.

# 5. Tests

python tests\gesture_test.py
python tests\controller_test.py
python tests\jump_test.py

# 6. Docker (only if Docker Desktop is installed and running)

docker build -t pawpilot .
docker run -p 8501:8501 pawpilot

# 7. Push to GitHub (needs Git; create an empty pawpilot repo first)

git init -b main
git add .
git commit -m "PawPilot"
git remote add origin https://github.com/surya323-ma/pawpilot.git
git push -u origin main
