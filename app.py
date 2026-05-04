# import cv2
# import numpy as np
# from deepface import DeepFace
# from flask import Flask, Response, jsonify, send_from_directory
# from flask_cors import CORS
# import threading
# import time
# import base64
# import os

# app = Flask(__name__, static_folder='static')
# CORS(app)

# # Global state
# current_emotion = {"emotion": "neutral", "confidence": 0.0, "all_scores": {}}
# frame_lock = threading.Lock()
# latest_frame = None
# camera_running = False
# cap = None

# EMOTION_CONFIG = {
#     "happy":    {"tempo": 140, "key": "C_major",  "instrument": "piano",  "color": "#FFD700", "emoji": "😊"},
#     "sad":      {"tempo": 60,  "key": "A_minor",  "instrument": "violin", "color": "#6A9FD4", "emoji": "😢"},
#     "angry":    {"tempo": 180, "key": "D_minor",  "instrument": "drums",  "color": "#E74C3C", "emoji": "😠"},
#     "surprise": {"tempo": 160, "key": "G_major",  "instrument": "guitar", "color": "#FF8C00", "emoji": "😮"},
#     "fear":     {"tempo": 90,  "key": "B_minor",  "instrument": "cello",  "color": "#8E44AD", "emoji": "😨"},
#     "disgust":  {"tempo": 70,  "key": "F_minor",  "instrument": "bass",   "color": "#27AE60", "emoji": "🤢"},
#     "neutral":  {"tempo": 100, "key": "C_major",  "instrument": "piano",  "color": "#95A5A6", "emoji": "😐"},
# }

# def detect_emotion_from_frame(frame):
#     """Detect emotion from a single frame"""
#     try:
#         result = DeepFace.analyze(
#             frame,
#             actions=['emotion'],
#             enforce_detection=False,
#             silent=True
#         )
#         if result and len(result) > 0:
#             emotions = result[0]['emotion']
#             dominant = result[0]['dominant_emotion']
#             confidence = emotions[dominant]
#             return dominant.lower(), confidence, emotions
#     except Exception as e:
#         pass
#     return "neutral", 50.0, {}

# def camera_thread():
#     """Background thread for camera capture and emotion detection"""
#     global current_emotion, latest_frame, camera_running, cap
    
#     cap = cv2.VideoCapture(0)
#     cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
#     cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
#     cap.set(cv2.CAP_PROP_FPS, 30)
    
#     frame_count = 0
    
#     while camera_running:
#         ret, frame = cap.read()
#         if not ret:
#             break
        
#         frame = cv2.flip(frame, 1)
        
#         # Detect emotion every 15 frames (smoother)
#         if frame_count % 15 == 0:
#             emotion, confidence, all_scores = detect_emotion_from_frame(frame)
#             with frame_lock:
#                 current_emotion = {
#                     "emotion": emotion,
#                     "confidence": round(confidence, 1),
#                     "all_scores": {k: round(v, 1) for k, v in all_scores.items()}
#                 }
        
#         # Draw face box and emotion label on frame
#         try:
#             faces = DeepFace.extract_faces(frame, enforce_detection=False, detector_backend='opencv')
#             for face_data in faces:
#                 region = face_data.get('facial_area', {})
#                 x = region.get('x', 0)
#                 y = region.get('y', 0)
#                 w = region.get('w', 0)
#                 h = region.get('h', 0)
                
#                 with frame_lock:
#                     emo = current_emotion["emotion"]
                
#                 color_map = {
#                     "happy": (0, 215, 255),
#                     "sad": (200, 120, 50),
#                     "angry": (50, 50, 220),
#                     "surprise": (0, 140, 255),
#                     "fear": (180, 50, 200),
#                     "neutral": (150, 150, 150),
#                     "disgust": (50, 180, 50),
#                 }
#                 color = color_map.get(emo, (255, 255, 255))
                
#                 cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
#                 label = emo.upper()
#                 cv2.putText(frame, label, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
#         except:
#             pass
        
#         # Encode frame to JPEG
#         _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
#         with frame_lock:
#             latest_frame = buffer.tobytes()
        
#         frame_count += 1
#         time.sleep(0.033)  # ~30fps
    
#     if cap:
#         cap.release()

# @app.route('/')
# def index():
#     return send_from_directory('static', 'index.html')

# @app.route('/start_camera', methods=['POST'])
# def start_camera():
#     global camera_running
#     if not camera_running:
#         camera_running = True
#         t = threading.Thread(target=camera_thread, daemon=True)
#         t.start()
#         time.sleep(1)
#     return jsonify({"status": "started"})

# @app.route('/stop_camera', methods=['POST'])
# def stop_camera():
#     global camera_running
#     camera_running = False
#     return jsonify({"status": "stopped"})

# @app.route('/video_feed')
# def video_feed():
#     def generate():
#         while True:
#             with frame_lock:
#                 frame = latest_frame
#             if frame:
#                 yield (b'--frame\r\n'
#                        b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
#             time.sleep(0.033)
#     return Response(generate(), mimetype='multipart/x-mixed-replace; boundary=frame')

# @app.route('/emotion')
# def get_emotion():
#     with frame_lock:
#         emo_data = current_emotion.copy()
    
#     emotion = emo_data.get("emotion", "neutral")
#     config = EMOTION_CONFIG.get(emotion, EMOTION_CONFIG["neutral"])
    
#     return jsonify({
#         **emo_data,
#         "config": config
#     })

# @app.route('/music_params')
# def music_params():
#     with frame_lock:
#         emo_data = current_emotion.copy()
#     emotion = emo_data.get("emotion", "neutral")
#     config = EMOTION_CONFIG.get(emotion, EMOTION_CONFIG["neutral"])
#     return jsonify({
#         "emotion": emotion,
#         "tempo": config["tempo"],
#         "key": config["key"],
#         "instrument": config["instrument"],
#         "color": config["color"],
#         "emoji": config["emoji"],
#         "confidence": emo_data.get("confidence", 0)
#     })

# if __name__ == '__main__':
#     os.makedirs('static', exist_ok=True)
#     print("\n" + "="*50)
#     print("🎵 Emotion Music Generator starting...")
#     print("📷 Open browser: http://localhost:5000")
#     print("="*50 + "\n")
#     app.run(debug=False, host='0.0.0.0', port=5000, threaded=True)

import cv2
import numpy as np
from deepface import DeepFace
from flask import Flask, Response, jsonify, send_from_directory
from flask_cors import CORS
import threading
import time
import os

app = Flask(__name__, static_folder='static')
CORS(app)

# Global state
current_emotion = {"emotion": "neutral", "confidence": 0.0, "all_scores": {}}
frame_lock = threading.Lock()
latest_frame = None
camera_running = False
camera_thread_ref = None
cap = None

EMOTION_CONFIG = {
    "happy":    {"tempo": 140, "key": "C_major",  "instrument": "piano",  "color": "#FFD700", "emoji": "😊"},
    "sad":      {"tempo": 60,  "key": "A_minor",  "instrument": "violin", "color": "#6A9FD4", "emoji": "😢"},
    "angry":    {"tempo": 180, "key": "D_minor",  "instrument": "drums",  "color": "#E74C3C", "emoji": "😠"},
    "surprise": {"tempo": 160, "key": "G_major",  "instrument": "guitar", "color": "#FF8C00", "emoji": "😮"},
    "fear":     {"tempo": 90,  "key": "B_minor",  "instrument": "cello",  "color": "#8E44AD", "emoji": "😨"},
    "disgust":  {"tempo": 70,  "key": "F_minor",  "instrument": "bass",   "color": "#27AE60", "emoji": "🤢"},
    "neutral":  {"tempo": 100, "key": "C_major",  "instrument": "piano",  "color": "#95A5A6", "emoji": "😐"},
}

COLOR_MAP = {
    "happy":    (0, 215, 255),
    "sad":      (200, 120, 50),
    "angry":    (50, 50, 220),
    "surprise": (0, 140, 255),
    "fear":     (180, 50, 200),
    "neutral":  (150, 150, 150),
    "disgust":  (50, 180, 50),
}


def detect_emotion_from_frame(frame):
    """Detect emotion from a single frame. Returns (emotion, confidence, all_scores)."""
    try:
        result = DeepFace.analyze(
            frame,
            actions=['emotion'],
            enforce_detection=False,
            silent=True,
            detector_backend='opencv'   # single backend for consistency
        )
        if result and len(result) > 0:
            face = result[0]
            emotions   = face['emotion']
            dominant   = face['dominant_emotion'].lower()
            confidence = emotions[dominant]
            region     = face.get('region', {})
            return dominant, round(confidence, 1), {k: round(v, 1) for k, v in emotions.items()}, region
    except Exception:
        pass
    return "neutral", 50.0, {}, {}


def camera_thread():
    """Background thread: capture frames, detect emotion, annotate, encode."""
    global current_emotion, latest_frame, camera_running, cap

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ Could not open camera.")
        camera_running = False
        return

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, 30)

    frame_count = 0

    try:
        while camera_running:
            ret, frame = cap.read()
            if not ret:
                print("⚠️  Failed to read frame — retrying...")
                time.sleep(0.1)
                continue

            frame = cv2.flip(frame, 1)

            # ── Emotion detection every 15 frames ──────────────────────────
            if frame_count % 15 == 0:
                emotion, confidence, all_scores, region = detect_emotion_from_frame(frame)

                # Annotate using region returned by DeepFace (no second API call)
                if region:
                    x = region.get('x', 0)
                    y = region.get('y', 0)
                    w = region.get('w', 0)
                    h = region.get('h', 0)
                    color = COLOR_MAP.get(emotion, (255, 255, 255))
                    cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
                    cv2.putText(
                        frame, emotion.upper(),
                        (x, max(y - 10, 10)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2
                    )

                with frame_lock:
                    current_emotion = {
                        "emotion":    emotion,
                        "confidence": confidence,
                        "all_scores": all_scores,
                    }
            else:
                # Still annotate with the last known emotion / region
                with frame_lock:
                    emo = current_emotion["emotion"]
                color = COLOR_MAP.get(emo, (255, 255, 255))

            # ── Encode frame ────────────────────────────────────────────────
            ok, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
            if ok:
                with frame_lock:
                    latest_frame = buffer.tobytes()

            frame_count += 1
            time.sleep(0.033)   # ~30 fps

    finally:
        # Always release camera, even on exception
        cap.release()
        cap = None
        print("📷 Camera released.")


# ── Routes ──────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')


@app.route('/start_camera', methods=['POST'])
def start_camera():
    global camera_running, camera_thread_ref

    if camera_running:
        return jsonify({"status": "already_running"})

    camera_running = True
    camera_thread_ref = threading.Thread(target=camera_thread, daemon=True)
    camera_thread_ref.start()
    time.sleep(1)   # brief warm-up
    return jsonify({"status": "started"})


@app.route('/stop_camera', methods=['POST'])
def stop_camera():
    global camera_running, latest_frame

    camera_running = False

    # Wait for thread to finish (max 3 s)
    if camera_thread_ref and camera_thread_ref.is_alive():
        camera_thread_ref.join(timeout=3)

    # Clear the last frame so video_feed doesn't serve stale data
    with frame_lock:
        latest_frame = None

    return jsonify({"status": "stopped"})


@app.route('/video_feed')
def video_feed():
    """MJPEG stream."""
    def generate():
        while True:
            with frame_lock:
                frame = latest_frame

            if frame:
                yield (
                    b'--frame\r\n'
                    b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n'
                )
            # Small sleep avoids busy-loop; does NOT block the stream
            # because Flask runs this generator in its own thread.
            time.sleep(0.033)

    return Response(
        generate(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )


@app.route('/emotion')
def get_emotion():
    with frame_lock:
        emo_data = current_emotion.copy()

    emotion = emo_data.get("emotion", "neutral")
    config  = EMOTION_CONFIG.get(emotion, EMOTION_CONFIG["neutral"])

    return jsonify({**emo_data, "config": config})


@app.route('/music_params')
def music_params():
    with frame_lock:
        emo_data = current_emotion.copy()

    emotion = emo_data.get("emotion", "neutral")
    config  = EMOTION_CONFIG.get(emotion, EMOTION_CONFIG["neutral"])

    return jsonify({
        "emotion":    emotion,
        "tempo":      config["tempo"],
        "key":        config["key"],
        "instrument": config["instrument"],
        "color":      config["color"],
        "emoji":      config["emoji"],
        "confidence": emo_data.get("confidence", 0),
    })


if __name__ == '__main__':
    os.makedirs('static', exist_ok=True)
    port = int(os.environ.get("PORT", 5000))
    print("\n" + "=" * 50)
    print("🎵 Emotion Music Generator starting...")
    print(f"📷 Open browser: http://localhost:{port}")
    print("=" * 50 + "\n")
    app.run(debug=False, host='0.0.0.0', port=port, threaded=True)