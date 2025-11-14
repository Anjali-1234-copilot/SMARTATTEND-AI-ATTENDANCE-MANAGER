"""
SmartAttend Configuration File
Centralized configuration for the attendance system
"""

import os
from pathlib import Path

# Application Info
APP_NAME = "SmartAttend"
APP_VERSION = "2.0"
APP_DESCRIPTION = "AI-Powered Attendance Management System"

# Paths
BASE_DIR = Path(__file__).parent
TRAINING_IMAGE_PATH = BASE_DIR / "TrainingImage"
TRAINING_LABEL_PATH = BASE_DIR / "TrainingImageLabel"
STUDENT_DETAILS_PATH = BASE_DIR / "StudentDetails"
ATTENDANCE_PATH = BASE_DIR / "Attendance"
HAARCASCADE_PATH = BASE_DIR / "haarcascade_frontalface_default.xml"

# Create directories if they don't exist
for path in [TRAINING_IMAGE_PATH, TRAINING_LABEL_PATH, STUDENT_DETAILS_PATH, ATTENDANCE_PATH]:
    path.mkdir(exist_ok=True)

# Face Recognition Settings
FACE_RECOGNITION_THRESHOLD = 70  # Confidence threshold for LBPH
DEEPFACE_THRESHOLD = 0.6  # Cosine similarity threshold for DeepFace
IMAGE_CAPTURE_COUNT = 60  # Number of images to capture per student
ATTENDANCE_DURATION = 20  # Seconds to capture attendance

# Camera Settings
CAMERA_WIDTH = 1280
CAMERA_HEIGHT = 720
CAMERA_INDEX = 0

# UI Theme Colors (Modern Dark Blue Theme)
THEME = {
    "bg_primary": "#0f172a",      # Dark blue background
    "bg_secondary": "#1e293b",    # Lighter dark blue
    "text_primary": "#e2e8f0",    # Light text
    "text_secondary": "#94a3b8",  # Gray text
    "accent_blue": "#3b82f6",     # Blue accent
    "accent_green": "#10b981",    # Green accent
    "accent_purple": "#8b5cf6",   # Purple accent
    "accent_red": "#ef4444",      # Red accent
    "accent_yellow": "#f59e0b",   # Yellow accent
}

# Database Settings (for web app)
MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
DATABASE_NAME = os.getenv("DATABASE_NAME", "smartattend_db")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "students")

# File Paths
STUDENT_DETAILS_CSV = STUDENT_DETAILS_PATH / "studentdetails.csv"
TRAINER_FILE = TRAINING_LABEL_PATH / "Trainner.yml"

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Text-to-Speech Settings
TTS_ENABLED = True
TTS_RATE = 150  # Words per minute

# Export Settings
EXPORT_FORMATS = ["csv", "xlsx"]
DATE_FORMAT = "%Y-%m-%d"
TIME_FORMAT = "%H:%M:%S"
DATETIME_FORMAT = f"{DATE_FORMAT} {TIME_FORMAT}"

# Security Settings
PASSWORD_MIN_LENGTH = 8
SESSION_TIMEOUT = 3600  # 1 hour in seconds

# Feature Flags
ENABLE_MULTI_CAMERA = True
ENABLE_REAL_TIME_UPDATES = True
ENABLE_EXPORT = True
ENABLE_ANALYTICS = True

print(f"✅ {APP_NAME} v{APP_VERSION} - Configuration loaded successfully")
