# 🚗 Hill Climb Racing — Gesture Control with OpenCV & MediaPipe

> Control Hill Climb Racing with your bare hands using your webcam. No keyboard. No controller. Just your fingers.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green?style=flat-square&logo=opencv)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Latest-orange?style=flat-square)
![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-Latest-red?style=flat-square)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey?style=flat-square&logo=windows)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

---

## 📸 Demo

> Open Hill Climb Racing in your browser or emulator, run the script, and control the car using hand gestures in front of your webcam.

---

## ✨ Features

- 🖐️ Real-time hand tracking using **MediaPipe Hands**
- ⚡ **Finger count based gesture detection** — open hand = gas, closed = brake
- 🚀 **Wrist height speed zones** — raise hand higher for full throttle
- 🎮 Simulates **held key presses** via `pyautogui.keyDown/keyUp`
- 🧹 **Gesture stabilizer buffer** (deque of 5 frames) to eliminate flicker
- 📊 **Smoothed FPS counter** averaged over 30 frames
- 🔲 Live preview with **zone indicator line**, **wrist dot**, and **color-coded action label**

---

## 🎮 Gesture Mapping

| Gesture | Hand Position | Action | Key Held |
|--------|--------------|--------|----------|
| ✋ 4+ fingers open | Hand raised above zone line | Accelerate Fast | `→` Right (held) |
| ✋ 4+ fingers open | Hand below zone line | Accelerate | `→` Right (held) |
| ☝️ 1 or 0 fingers | Any position | Brake / Reverse | `←` Left (held) |
| 🤚 No hand detected | — | None | _(all keys released)_ |

> 💡 The **yellow zone line** on screen marks the 40% height threshold for fast vs normal acceleration.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| `Python 3.8+` | Core language |
| `OpenCV` | Webcam capture, frame processing & preview window |
| `MediaPipe` | Real-time hand landmark detection |
| `PyAutoGUI` | Simulating held keyboard inputs |
| `collections.deque` | Gesture buffer & FPS smoothing |

---

## 📁 Project Structure

```
HILL-CLIMB-OPENCV/
│
├── main.py               
├── requirements.txt     
├── .gitignore            
└── README.md             
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Manthan-gupta-21906/hill-climb-opencv
cd hill-climb-opencv
```

### 2. Create a virtual environment

```bash
python -m venv cv_env
```

### 3. Activate the virtual environment

```bash
# Windows
cv_env\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

```bash
python main.py
```

A window titled **"Hill Climb CV Control"** will open showing your webcam feed with:
- Live **FPS** counter (top left)
- Current **action label** in color (ACCELERATE / ACCELERATE FAST / BRAKE)
- **Yellow zone line** at 40% height — raise hand above it for full throttle
- **Wrist dot** that changes color based on speed zone

> Press **`ESC`** to quit safely — all keys are released on exit.

---

## 🔧 Configuration

Tweak these at the top of `main.py` to adjust sensitivity:

| Variable | Default | Description |
|----------|---------|-------------|
| `maxlen` (gesture_buffer) | `5` | Frames to stabilize gesture (higher = smoother but slower) |
| `maxlen` (fps_buffer) | `30` | Frames to average FPS over |
| `min_detection_confidence` | `0.6` | Hand detection confidence threshold |
| `min_tracking_confidence` | `0.6` | Hand tracking confidence threshold |
| `wrist_y < 0.4` | `0.4` | Height threshold for fast acceleration zone |
| `fingers >= 4` | `4` | Minimum fingers for accelerate gesture |
| `fingers <= 1` | `1` | Maximum fingers for brake gesture |

---

## 📋 Requirements

```
opencv-python
mediapipe
pyautogui
```

Install all with:

```bash
pip install -r requirements.txt
```

---

## 💡 How It Works

1. Each frame is **downscaled to 40%** for faster MediaPipe processing
2. **MediaPipe** detects hand landmarks on the small frame
3. **Finger count** is determined by comparing fingertip y-position to knuckle y-position
4. **Wrist height** (landmark 0) determines speed zone — above 40% of frame = fast zone
5. Gesture is passed through a **5-frame deque buffer** — most frequent gesture wins (anti-flicker)
6. If gesture changed → old keys are released, new key is held down via `pyautogui.keyDown`
7. On exit, **both keys are force-released** to prevent stuck inputs

---


## 🚀 Future Improvements

- [ ] Add **nitro boost** gesture (fist punch forward)
- [ ] Add **pause** gesture (open palm hold for 1 second)
- [ ] Support **two-hand control** (left hand = brake, right = gas simultaneously)
- [ ] Cross-platform support (Linux / macOS)
- [ ] GUI settings panel for live threshold adjustment
- [ ] Auto-calibration based on user's hand size

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.
---

> If you found this useful, consider giving it a ⭐ on GitHub!