from flask import Flask
from flask import render_template
from flask import Response
from flask import redirect
from flask import url_for
from flask import request

import cv2
import os
import numpy as np
import face_recognition
from datetime import datetime

# =========================================================
# FLASK APP
# =========================================================

app = Flask(__name__)

# =========================================================
# FOLDERS
# =========================================================

CRIMINAL_FOLDER = "criminal_database"
AUTHORIZED_FOLDER = "authorized_database"

UPLOAD_FOLDER = "static/uploads"

LOG_FILE = "detection_logs/logs.txt"

# =========================================================
# CAMERA
# =========================================================

camera = cv2.VideoCapture(0)

camera_running = False

# =========================================================
# DETECTION VARIABLES
# =========================================================

detected_name = "No Face Found"

detected_status = "NO FACE"

detected_threat = "LOW"

detected_confidence = "0%"

detected_dob = "Unknown"

detected_nationality = "Unknown"

detected_time = "--"

detected_message = "AI waiting for detection..."

detected_color = "#00aa00"

profile_image = "/static/images/profile.png"

crime_type = "Unknown"

case_id = "N/A"

last_seen = "Unknown"

# =========================================================
# LOAD KNOWN FACES
# =========================================================

known_face_encodings = []

known_face_names = []

known_face_status = []

# =========================================================
# LOAD CRIMINALS
# =========================================================

if os.path.exists(CRIMINAL_FOLDER):

    for file in os.listdir(CRIMINAL_FOLDER):

        path = os.path.join(
            CRIMINAL_FOLDER,
            file
        )

        # SKIP FOLDERS

        if not os.path.isfile(path):
            continue

        try:

            image = face_recognition.load_image_file(path)

            encodings = face_recognition.face_encodings(image)

            if len(encodings) > 0:

                encoding = encodings[0]

                known_face_encodings.append(
                    encoding
                )

                known_face_names.append(
                    os.path.splitext(file)[0]
                )

                known_face_status.append(
                    "CRIMINAL"
                )

        except Exception as e:

            print(
                f"Skipping file {file}: {e}"
            )

# =========================================================
# LOAD AUTHORIZED
# =========================================================

if os.path.exists(AUTHORIZED_FOLDER):

    for file in os.listdir(AUTHORIZED_FOLDER):

        path = os.path.join(
            AUTHORIZED_FOLDER,
            file
        )

        # SKIP FOLDERS

        if not os.path.isfile(path):
            continue

        try:

            image = face_recognition.load_image_file(path)

            encodings = face_recognition.face_encodings(image)

            if len(encodings) > 0:

                encoding = encodings[0]

                known_face_encodings.append(
                    encoding
                )

                known_face_names.append(
                    os.path.splitext(file)[0]
                )

                known_face_status.append(
                    "AUTHORIZED"
                )

        except Exception as e:

            print(
                f"Skipping file {file}: {e}"
            )

# =========================================================
# WRITE LOG
# =========================================================

def write_log(message):

    os.makedirs(
        "detection_logs",
        exist_ok=True
    )

    with open(LOG_FILE, "a") as file:

        file.write(
            f"{datetime.now()} : {message}\n"
        )

# =========================================================
# GENERATE FRAMES
# =========================================================

def generate_frames():

    global camera_running

    global detected_name
    global detected_status
    global detected_threat
    global detected_confidence
    global detected_dob
    global detected_nationality
    global detected_time
    global detected_message
    global detected_color
    global profile_image

    global crime_type
    global case_id
    global last_seen

    while True:

        # =====================================================
        # CAMERA OFF SCREEN
        # =====================================================

        if not camera_running:

            black = np.zeros(
                (720,1280,3),
                dtype=np.uint8
            )

            cv2.rectangle(
                black,
                (150,180),
                (1130,540),
                (20,20,20),
                -1
            )

            cv2.rectangle(
                black,
                (150,180),
                (1130,540),
                (0,0,255),
                5
            )

            cv2.putText(
                black,
                "AI SURVEILLANCE ALERT",
                (260,260),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.5,
                (0,0,255),
                4
            )

            cv2.putText(
                black,
                "CAMERA LOCKED",
                (330,360),
                cv2.FONT_HERSHEY_SIMPLEX,
                2,
                (0,255,255),
                5
            )

            cv2.putText(
                black,
                "Threat Detection Triggered",
                (330,430),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255,255,255),
                3
            )

            cv2.putText(
                black,
                "Monitoring Paused Automatically",
                (270,500),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (180,180,180),
                2
            )

            ret, buffer = cv2.imencode(
                '.jpg',
                black
            )

            frame = buffer.tobytes()

            yield (
                b'--frame\r\n'
                b'Content-Type: image/jpeg\r\n\r\n' +
                frame +
                b'\r\n'
            )

            continue

        # =====================================================
        # CAMERA ACTIVE
        # =====================================================

        success, frame = camera.read()

        if not success:
            continue

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        face_locations = face_recognition.face_locations(
            rgb
        )

        face_encodings = face_recognition.face_encodings(
            rgb,
            face_locations
        )

        # =====================================================
        # FACE LOOP
        # =====================================================

        for face_encoding, face_location in zip(
            face_encodings,
            face_locations
        ):

            top, right, bottom, left = face_location

                    # =====================================================
        # FACE LOOP
        # =====================================================

        for face_encoding, face_location in zip(
            face_encodings,
            face_locations
        ):

            top, right, bottom, left = face_location

            # =================================================
            # ADVANCED AI FACE MATCHING
            # =================================================

            name = "UNKNOWN"

            status = "UNKNOWN"

            color = (0,255,255)

            match_index = -1

            # =================================================
            # DATABASE CHECK
            # =================================================

            if len(known_face_encodings) > 0:

                face_distances = face_recognition.face_distance(
                    known_face_encodings,
                    face_encoding
                )

                best_match_index = np.argmin(
                    face_distances
                )

                best_distance = face_distances[
                    best_match_index
                ]

                print(
                    f"FACE DISTANCE : {best_distance}"
                )

                # =================================================
                # STRICT MATCHING
                # =================================================

                if best_distance < 0.45:

                    match_index = best_match_index

                    name = known_face_names[
                        match_index
                    ]

                    status = known_face_status[
                        match_index
                    ]

            # =================================================
            # MATCH FOUND
            # =================================================

            if match_index != -1:

                # =============================================
                # CRIMINAL
                # =============================================

                if status == "CRIMINAL":

                    color = (0,0,255)

                    detected_name = name

                    detected_status = (
                        "CRIMINAL DETECTED"
                    )

                    detected_threat = "HIGH"

                    detected_confidence = "97%"

                    crime_type = "Cyber Crime"

                    case_id = "IND-CR-4471"

                    last_seen = "Chennai"

                    detected_dob = "12-03-1995"

                    detected_nationality = "Indian"

                    detected_time = str(
                        datetime.now().strftime(
                            "%H:%M:%S"
                        )
                    )

                    detected_message = (
                        "⚠ HIGH RISK ALERT : "
                        "Dangerous criminal detected. "
                        "Immediate security response required."
                    )

                    detected_color = "#ff0000"

                    face_crop = frame[
                        top:bottom,
                        left:right
                    ]

                    if face_crop.size > 0:

                        cv2.imwrite(
                            "static/images/live_detected.jpg",
                            face_crop
                        )

                        profile_image = (
                            "/static/images/live_detected.jpg"
                        )

                    write_log(
                        f"CRIMINAL DETECTED : {name}"
                    )

                    camera_running = False

                # =============================================
                # AUTHORIZED
                # =============================================

                elif status == "AUTHORIZED":

                    color = (0,255,0)

                    detected_name = name

                    detected_status = (
                        "AUTHORIZED USER"
                    )

                    detected_threat = "SAFE"

                    detected_confidence = "99%"

                    detected_dob = "Verified"

                    detected_nationality = "Indian"

                    detected_time = str(
                        datetime.now().strftime(
                            "%H:%M:%S"
                        )
                    )

                    detected_message = (
                        "SAFE STATUS : "
                        "Authorized person verified successfully."
                    )

                    detected_color = "#00aa00"

                    face_crop = frame[
                        top:bottom,
                        left:right
                    ]

                    if face_crop.size > 0:

                        cv2.imwrite(
                            "static/images/live_detected.jpg",
                            face_crop
                        )

                        profile_image = (
                            "/static/images/live_detected.jpg"
                        )

                    write_log(
                        f"AUTHORIZED USER : {name}"
                    )

            # =================================================
            # UNKNOWN PERSON
            # =================================================

            else:

                detected_name = "Unknown Person"

                detected_status = "UNKNOWN PERSON"

                detected_threat = "MEDIUM"

                detected_confidence = "65%"

                detected_dob = "Unknown"

                detected_nationality = "Unknown"

                detected_time = str(
                    datetime.now().strftime(
                        "%H:%M:%S"
                    )
                )

                detected_message = (
                    "⚠ UNKNOWN PERSON DETECTED. "
                    "No database match found."
                )

                detected_color = "#ffaa00"

                face_crop = frame[
                    top:bottom,
                    left:right
                ]

                if face_crop.size > 0:

                    cv2.imwrite(
                        "static/images/live_detected.jpg",
                        face_crop
                    )

                    profile_image = (
                        "/static/images/live_detected.jpg"
                    )

            # =================================================
            # FACE BOX
            # =================================================

            cv2.rectangle(
                frame,
                (left, top),
                (right, bottom),
                color,
                3
            )

            # =================================================
            # LABEL BOX
            # =================================================

            cv2.rectangle(
                frame,
                (left, top - 35),
                (right, top),
                color,
                cv2.FILLED
            )

            # =================================================
            # LABEL TEXT
            # =================================================

            cv2.putText(
                frame,
                f"{status} : {name}",
                (left + 6, top - 6),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255,255,255),
                2
            )

            status = known_face_status[match_index]

                # =============================================
                # CRIMINAL
                # =============================================

            if status == "CRIMINAL":

                    color = (0,0,255)

                    detected_name = name

                    detected_status = (
                        "CRIMINAL DETECTED"
                    )

                    detected_threat = "HIGH"

                    detected_confidence = "97%"

                    crime_type = "Cyber Crime"

                    case_id = "IND-CR-4471"

                    last_seen = "Chennai"

                    detected_dob = "12-03-1995"

                    detected_nationality = "Indian"

                    detected_time = str(
                        datetime.now().strftime(
                            "%H:%M:%S"
                        )
                    )

                    detected_message = (
                        "⚠ HIGH RISK ALERT : "
                        "Dangerous criminal detected. "
                        "Subject classified as "
                        "SUSPICIOUS and THREAT "
                        "LEVEL HIGH. Immediate "
                        "security response required."
                    )

                    detected_color = "#ff0000"

                    # LIVE FACE IMAGE

                    face_crop = frame[
                        top:bottom,
                        left:right
                    ]

                    if face_crop.size > 0:

                        cv2.imwrite(
                            "static/images/live_detected.jpg",
                            face_crop
                        )

                        profile_image = (
                            "/static/images/live_detected.jpg"
                        )

                    write_log(
                        f"CRIMINAL DETECTED : {name}"
                    )

                    # AUTO CAMERA LOCK

                    camera_running = False

                # =============================================
                # AUTHORIZED
                # =============================================

            elif status == "AUTHORIZED":

                    color = (0,255,0)

                    detected_name = name

                    detected_status = (
                        "AUTHORIZED USER"
                    )

                    detected_threat = "SAFE"

                    detected_confidence = "99%"

                    detected_dob = "Verified"

                    detected_nationality = "Indian"

                    detected_time = str(
                        datetime.now().strftime(
                            "%H:%M:%S"
                        )
                    )

                    detected_message = (
                        "SAFE STATUS : "
                        "Authorized person verified "
                        "successfully. No suspicious "
                        "activity detected."
                    )

                    detected_color = "#00aa00"

                    # LIVE FACE IMAGE

                    face_crop = frame[
                        top:bottom,
                        left:right
                    ]

                    if face_crop.size > 0:

                        cv2.imwrite(
                            "static/images/live_detected.jpg",
                            face_crop
                        )

                        profile_image = (
                            "/static/images/live_detected.jpg"
                        )

                    write_log(
                        f"AUTHORIZED USER : {name}"
                    )

            # =================================================
            # UNKNOWN
            # =================================================

            else:

                detected_name = "Unknown Person"

                detected_status = "UNKNOWN PERSON"

                detected_threat = "MEDIUM"

                detected_confidence = "65%"

                detected_dob = "Unknown"

                detected_nationality = "Unknown"

                detected_time = str(
                    datetime.now().strftime(
                        "%H:%M:%S"
                    )
                )

                detected_message = (
                    "⚠ SUSPICIOUS UNKNOWN "
                    "PERSON DETECTED. "
                    "No database match found. "
                    "Manual investigation "
                    "recommended."
                )

                detected_color = "#ffaa00"

                # LIVE FACE IMAGE

                face_crop = frame[
                    top:bottom,
                    left:right
                ]

                if face_crop.size > 0:

                    cv2.imwrite(
                        "static/images/live_detected.jpg",
                        face_crop
                    )

                    profile_image = (
                        "/static/images/live_detected.jpg"
                    )

            # =================================================
            # FACE BOX
            # =================================================

            cv2.rectangle(
                frame,
                (left, top),
                (right, bottom),
                color,
                3
            )

            # =================================================
            # LABEL BOX
            # =================================================

            cv2.rectangle(
                frame,
                (left, top - 35),
                (right, top),
                color,
                cv2.FILLED
            )

            # =================================================
            # LABEL TEXT
            # =================================================

            cv2.putText(
                frame,
                f"{status} : {name}",
                (left + 6, top - 6),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255,255,255),
                2
            )

        # =====================================================
        # AI TITLE
        # =====================================================

        cv2.putText(
            frame,
            "GuardianEye AI Surveillance",
            (20,40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,255),
            2
        )

        ret, buffer = cv2.imencode(
            '.jpg',
            frame
        )

        frame = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n' +
            frame +
            b'\r\n'
        )

# =========================================================
# LOGIN
# =========================================================

@app.route('/')
def login():

    global camera_running

    camera_running = False

    return render_template(
        'login.html'
    )

# =========================================================
# SIGNUP
# =========================================================

@app.route('/signup')
def signup():

    return render_template(
        'signup.html'
    )

# =========================================================
# DASHBOARD
# =========================================================

@app.route('/dashboard')
def dashboard():

    logs_data = []

    if os.path.exists(LOG_FILE):

        with open(LOG_FILE, 'r') as file:

            logs_data = file.readlines()

    return render_template(

        'dashboard.html',

        detected_name=detected_name,
        detected_status=detected_status,
        detected_threat=detected_threat,
        detected_confidence=detected_confidence,
        detected_dob=detected_dob,
        detected_nationality=detected_nationality,
        detected_time=detected_time,
        detected_message=detected_message,
        detected_color=detected_color,
        profile_image=profile_image,
        crime_type=crime_type,
        case_id=case_id,
        last_seen=last_seen,
        logs_data=logs_data[::-1]

    )

# =========================================================
# VIDEO FEED
# =========================================================

@app.route('/video_feed')
def video_feed():

    return Response(

        generate_frames(),

        mimetype='multipart/x-mixed-replace; boundary=frame'
    )

# =========================================================
# START CAMERA
# =========================================================

@app.route('/start_camera')
def start_camera():

    global camera_running

    camera_running = True

    return redirect(
        url_for('dashboard')
    )

# =========================================================
# STOP CAMERA
# =========================================================

@app.route('/stop_camera')
def stop_camera():

    global camera_running

    camera_running = False

    return redirect(
        url_for('dashboard')
    )

# =========================================================
# DETECT FACE
# =========================================================

@app.route('/detect_face')
def detect_face():

    global detected_message

    detected_message = (
        "Manual AI face scan triggered successfully."
    )

    return redirect(
        url_for('dashboard')
    )

# =========================================================
# UPLOAD PAGE
# =========================================================

@app.route('/upload_scan_page')
def upload_scan_page():

    return render_template(
        'upload_scan.html'
    )

# =========================================================
# UPLOAD SCAN
# =========================================================

@app.route('/upload_scan', methods=['POST'])
def upload_scan():

    if 'file' not in request.files:

        return redirect(
            url_for('dashboard')
        )

    file = request.files['file']

    if file.filename == '':

        return redirect(
            url_for('dashboard')
        )

    os.makedirs(
        UPLOAD_FOLDER,
        exist_ok=True
    )

    path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    file.save(path)

    write_log(
        f"UPLOAD SCAN : {file.filename}"
    )

    return redirect(
        url_for('dashboard')
    )

# =========================================================
# CRIMINAL DATABASE
# =========================================================

@app.route('/criminals')
def criminals():

    criminals_list = []

    if os.path.exists(CRIMINAL_FOLDER):

        for file in os.listdir(CRIMINAL_FOLDER):

            if os.path.isfile(
                os.path.join(
                    CRIMINAL_FOLDER,
                    file
                )
            ):

                criminals_list.append(
                    os.path.splitext(file)[0]
                )

    return render_template(
        'criminals.html',
        criminals=criminals_list
    )

# =========================================================
# AUTHORIZED USERS
# =========================================================

@app.route('/authorized')
def authorized():

    users_list = []

    if os.path.exists(AUTHORIZED_FOLDER):

        for file in os.listdir(AUTHORIZED_FOLDER):

            if os.path.isfile(
                os.path.join(
                    AUTHORIZED_FOLDER,
                    file
                )
            ):

                users_list.append(
                    os.path.splitext(file)[0]
                )

    return render_template(
        'authorized.html',
        users=users_list
    )

# =========================================================
# THREAT ANALYSIS
# =========================================================

@app.route('/threat')
def threat():

    return render_template(
        'analysis.html'
    )

# =========================================================
# SETTINGS
# =========================================================

@app.route('/settings')
def settings():

    return render_template(
        'settings.html'
    )

# =========================================================
# LOGS
# =========================================================

@app.route('/logs')
def logs():

    logs_data = []

    if os.path.exists(LOG_FILE):

        with open(LOG_FILE, 'r') as file:

            logs_data = file.readlines()

    return render_template(
        'logs.html',
        logs_data=logs_data
    )

# =========================================================
# LOGOUT
# =========================================================

@app.route('/logout')
def logout():

    global camera_running

    camera_running = False

    return redirect(
        url_for('login')
    )

# =========================================================
# MAIN
# =========================================================

if __name__ == '__main__':

    app.run(
        debug=True
    )