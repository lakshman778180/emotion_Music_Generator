# 🎵 Emotion Music Generator
### Apke chehere ki emotion se real-time music banane wala AI project!

---

## 🚀 A to Z Setup Guide (Windows / Mac / Linux)

---

### STEP 1 — Python Install Karo
Python 3.9 ya 3.10 chahiye (3.11+ avoid karo DeepFace ke liye).

Download karo: https://www.python.org/downloads/release/python-3100/

Check karo:
```bash
python --version
```

---

### STEP 2 — Project Folder Mein Jao

```bash
cd emotion-music-project
```

---

### STEP 3 — Virtual Environment Banao (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

Activate hone par `(venv)` dikhega prompt mein.

---

### STEP 4 — Libraries Install Karo

```bash
pip install -r requirements.txt
```

⚠️ Yeh thoda time lega (DeepFace + TensorFlow bade hain ~500MB).
Agar internet slow hai, chai pi lo ☕

---

### STEP 5 — Server Chalu Karo

```bash
python app.py
```

Output kuch aisa dikhega:
```
==================================================
🎵 Emotion Music Generator starting...
📷 Open browser: http://localhost:5000
==================================================
```

---

### STEP 6 — Browser Mein Open Karo

```
http://localhost:5000
```

---

### STEP 7 — Use Karo!

1. **"Camera Chalu Karo"** button dabao
2. Camera permission allow karo
3. Apna chehra dikhao camera ko
4. Emotion detect hoga (happy, sad, angry, etc.)
5. **"Music Bajao"** dabao — emotion ke hisaab se music banega!

---

## 🎭 Emotions & Music Mapping

| Emotion | BPM | Musical Key | Sound Feel |
|---------|-----|-------------|------------|
| 😊 Happy | 140 | C Major | Bright, bouncy |
| 😢 Sad | 60 | A Minor | Slow, melancholic |
| 😠 Angry | 180 | D Minor | Fast, intense |
| 😮 Surprise | 160 | G Major | Energetic |
| 😨 Fear | 90 | B Minor | Tense, dark |
| 🤢 Disgust | 70 | F Minor | Low, heavy |
| 😐 Neutral | 100 | C Major | Balanced |

---

## ❗ Common Errors & Fix

**Error: No module named 'cv2'**
```bash
pip install opencv-python
```

**Error: Camera not found**
- Check karo webcam connected hai
- Doosri app camera use to nahi kar rahi (Zoom, etc.)
- Try karo: `cap = cv2.VideoCapture(1)` in app.py (line 47)

**Error: ModuleNotFoundError deepface**
```bash
pip install deepface tf-keras
```

**Port already in use**
```bash
# Change port in app.py last line:
app.run(port=5001)
# Phir browser mein: http://localhost:5001
```

---

## 📁 Project Structure

```
emotion-music-project/
│
├── app.py              ← Main Python backend (Flask server)
├── requirements.txt    ← Sari libraries
├── README.md           ← Yeh file
│
└── static/
    └── index.html      ← Frontend (Camera + Music UI)
```

---

## 🔧 Customization Ideas

1. **Naya emotion add karo** — `EMOTION_CONFIG` dict mein
2. **BPM change karo** — har emotion ke liye tempo adjust karo
3. **MusicGen integrate karo** — Meta ka actual AI music model
4. **History save karo** — emotion log CSV mein save karo
5. **Mobile app banao** — Flask ko ngrok se expose karo

---

## 📊 Tech Stack

- **Backend:** Python + Flask
- **AI Model:** DeepFace (emotion detection)
- **Computer Vision:** OpenCV
- **Frontend:** HTML + CSS + JavaScript
- **Music Engine:** Tone.js (web audio synthesis)
- **Real-time:** MJPEG video streaming

---

## 🏆 Resume Mein Kaise Likhein

```
Emotion-Based Real-Time Music Generator (Python, Flask, DeepFace, Tone.js)
• Developed an AI system that detects facial emotions using DeepFace (CV model) 
  and generates context-appropriate music in real-time using Tone.js
• Achieved <1s latency emotion-to-music pipeline using MJPEG streaming
• Implemented 7-class emotion classification with confidence scoring
```

---

Made with ❤️ | AI + Music = Magic 🎵
