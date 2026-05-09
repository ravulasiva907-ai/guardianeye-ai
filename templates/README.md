# GuardianEye AI Surveillance System

GuardianEye AI is a real-time AI-powered criminal detection and surveillance dashboard built using:

- Python
- Flask
- OpenCV
- face_recognition
- HTML
- CSS
- JavaScript

The system performs:

✅ Live Camera Monitoring  
✅ Face Detection  
✅ Criminal Recognition  
✅ Authorized User Verification  
✅ Unknown Person Detection  
✅ AI Threat Alerts  
✅ Real-Time Detection Logs  
✅ Automatic Camera Lock on Criminal Detection  
✅ Professional AI Dashboard  

---

# PROJECT FEATURES

## 1. Live Face Detection

- Real-time webcam feed
- AI scans faces continuously
- Face boxes displayed on camera
- Criminal / Authorized / Unknown labels shown

---

## 2. Criminal Detection

When criminal face detected:

- Red alert triggered
- Camera automatically locked
- AI warning displayed
- Detection logs generated
- Criminal profile details shown

---

## 3. Authorized User Verification

Authorized persons are detected with:

- Green status
- SAFE level
- Verified message

---

## 4. Unknown Person Detection

Unknown faces generate:

- Suspicious warning
- Medium threat level
- AI monitoring alert

---

## 5. AI Surveillance Dashboard

Dashboard includes:

- Live camera
- Detection intelligence panel
- AI assistant
- Threat analysis
- Detection logs
- Sidebar navigation

---

# PROJECT FOLDER STRUCTURE

GuardianEye_AI/
│
├── app.py
├── requirements.txt
│
├── criminal_database/
├── authorized_database/
├── detection_logs/
│
├── static/
│   ├── css/
│   │   ├── style.css
│   │   └── auth.css
│   │
│   ├── js/
│   │   └── script.js
│   │
│   ├── images/
│   │   ├── profile.png
│   │   ├── criminal.png
│   │   ├── authorized.png
│   │   ├── unknown.png
│   │   └── live_detected.jpg
│   │
│   └── uploads/
│
└── templates/
    ├── login.html
    ├── signup.html
    ├── dashboard.html
    ├── criminals.html
    ├── authorized.html
    ├── logs.html
    ├── settings.html
    ├── analysis.html
    └── upload_scan.html

---

# REQUIRED LIBRARIES

Install all libraries using:

pip install flask
pip install opencv-python
pip install numpy
pip install face_recognition
pip install cmake
pip install dlib

OR

pip install -r requirements.txt

---

# REQUIREMENTS.TXT

Create file:

requirements.txt

Paste:

Flask
opencv-python
numpy
face_recognition
cmake
dlib

---

# HOW TO DOWNLOAD PROJECT TO OTHER LAPTOP

## METHOD 1 — COPY PROJECT FOLDER

Simply copy:

GuardianEye_AI/

folder to another laptop using:

- Pendrive
- Google Drive
- GitHub
- ZIP file

---

# HOW TO RUN PROJECT ON OTHER LAPTOP

## STEP 1 — INSTALL PYTHON

Download Python:

https://www.python.org/downloads/

IMPORTANT:

✔ Enable:

ADD PYTHON TO PATH

during installation.

---

## STEP 2 — OPEN PROJECT

Open:

GuardianEye_AI

inside VS Code.

---

## STEP 3 — OPEN TERMINAL

VS Code:

Terminal → New Terminal

---

## STEP 4 — INSTALL LIBRARIES

Run:

pip install flask

Then:

pip install opencv-python

Then:

pip install numpy

Then:

pip install face_recognition

Then:

pip install cmake

Then:

pip install dlib

---

# DLIB INSTALL FIX (IMPORTANT)

If dlib installation fails:

Download matching wheel file:

Example:

dlib-19.22.99-cp310-cp310-win_amd64.whl

Then place inside project folder.

Install using:

pip install dlib-19.22.99-cp310-cp310-win_amd64.whl

---

# STEP 5 — RUN PROJECT

Run:

python app.py

---

# STEP 6 — OPEN BROWSER

Open:

http://127.0.0.1:5000

---

# HOW TO ADD CRIMINAL FACES

Put images inside:

criminal_database/

Example:

criminal_database/
    john.jpg
    alex.png

---

# HOW TO ADD AUTHORIZED USERS

Put images inside:

authorized_database/

Example:

authorized_database/
    admin.jpg
    officer.png

---

# IMPORTANT IMAGE RULES

✔ One clear face per image  
✔ Front face preferred  
✔ JPG or PNG format  
✔ Good lighting recommended  

---

# HOW SYSTEM WORKS

Camera Feed
    ↓
AI Face Detection
    ↓
Face Recognition
    ↓
Compare With Database
    ↓

IF CRIMINAL:
    RED ALERT
    CAMERA LOCK
    AI WARNING

IF AUTHORIZED:
    SAFE VERIFIED

IF UNKNOWN:
    SUSPICIOUS PERSON ALERT

---

# AI ALERT SYSTEM

The AI assistant dynamically generates:

- Threat alerts
- Security warnings
- Monitoring status
- Suspicious activity messages

---

# DETECTION LOGS

All detections saved in:

detection_logs/logs.txt

---

# FUTURE UPGRADES

Possible future upgrades:

- ESP32 Camera Integration
- Email Alerts
- SMS Alerts
- Firebase Database
- Cloud AI Monitoring
- Weapon Detection
- Number Plate Recognition
- Voice Alerts
- AI Chatbot Integration

---

# DEVELOPED PROJECT

GuardianEye AI
Real-Time Criminal Intelligence Surveillance System

Built Using:
Python + Flask + OpenCV + AI Face Recognition