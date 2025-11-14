
# 🎓 SmartAttend - AI-Powered Attendance Management System

[![Made with Python](http://ForTheBadge.com/images/badges/made-with-python.svg)](https://www.python.org/)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Next.js](https://img.shields.io/badge/Next.js-15-black)](https://nextjs.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> A modern, intelligent attendance management system powered by deep learning facial recognition technology. Built with Python, Flask, Next.js, and MongoDB.

## 🌟 Features

### Core Capabilities
- ✅ **Real-time Face Recognition** - Instant attendance marking using advanced AI models
- 🎯 **High Accuracy** - DeepFace with Facenet512 and MTCNN detection
- 📊 **Smart Analytics** - Automated attendance percentage calculation
- 🔐 **Secure Authentication** - Role-based access for students and teachers
- 📱 **Responsive Design** - Works seamlessly on desktop and mobile
- 🌐 **Dual Architecture** - Desktop app (Tkinter) + Modern web app (Next.js)
- 📈 **Export Reports** - Generate Excel/CSV attendance reports
- 🔄 **Real-time Updates** - Socket.io for live attendance tracking
- 🎨 **Modern UI/UX** - Dark theme with smooth animations

### Advanced Features
- Multi-camera support for large classrooms
- Duplicate detection prevention
- Subject-wise attendance tracking
- Automated model training pipeline
- Health monitoring for AI models
- Text-to-speech feedback
- Cloud-based data storage

## 🏗️ Architecture

```
SmartAttend/
├── 🖥️ Desktop App (Python + Tkinter)
│   ├── Face Registration
│   ├── Model Training
│   └── Attendance Marking
│
└── 🌐 Web App (Full Stack)
    ├── Frontend (Next.js 15 + React 19 + TypeScript)
    ├── Backend (Flask REST API)
    └── Database (MongoDB)
```

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- Node.js 18+ (for web app)
- MongoDB (local or cloud)
- Webcam
- 8GB RAM recommended

### Installation

#### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/smartattend.git
cd smartattend
```

#### 2️⃣ Desktop Application Setup
```bash
# Install Python dependencies
pip install -r requirements.txt

# Create required folders
mkdir TrainingImage Attendance StudentDetails TrainingImageLabel

# Run the desktop app
python attendance.py
```

#### 3️⃣ Web Application Setup

**Backend:**
```bash
cd backend
pip install -r requirements.txt

# Create .env file
echo MONGODB_URI=your_mongodb_connection_string > .env
echo DATABASE_NAME=smartattend_db >> .env
echo COLLECTION_NAME=students >> .env
echo THRESHOLD=0.6 >> .env

# Start Flask server
python app.py
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

Access the web app at `http://localhost:3000`

## 📖 Usage Guide

### Desktop Application

#### Step 1: Register Students
1. Click **"Register a new student"**
2. Enter Enrollment Number and Name
3. Click **"Take Image"** - System captures 50+ face images
4. Click **"Train Image"** - AI model learns the faces

#### Step 2: Mark Attendance
1. Click **"Take Attendance"**
2. Enter subject name
3. System recognizes faces for 20 seconds
4. Attendance automatically saved

#### Step 3: View Reports
1. Click **"View Attendance"**
2. Enter subject name
3. View attendance percentage and records

### Web Application

#### For Students:
- Register face via camera
- View personal attendance records
- Update profile details
- Join demo sessions

#### For Teachers:
- Start attendance sessions
- View class attendance reports
- Export data to Excel
- Manage multiple subjects

## 🛠️ Technology Stack

### AI & Computer Vision
- **DeepFace** - Face recognition with Facenet512
- **MTCNN** - Face detection
- **OpenCV** - Image processing
- **LBPH** - Local Binary Pattern Histogram

### Backend
- **Flask** - REST API framework
- **PyMongo** - MongoDB driver
- **Flask-CORS** - Cross-origin support
- **Flask-Bcrypt** - Password encryption
- **Socket.io** - Real-time communication

### Frontend
- **Next.js 15** - React framework
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **Framer Motion** - Animations
- **face-api.js** - Browser face detection

### Desktop
- **Tkinter** - GUI framework
- **PIL/Pillow** - Image handling
- **pyttsx3** - Text-to-speech

## 📊 How It Works

### Recognition Pipeline
```
Camera Feed → Face Detection (MTCNN) → Feature Extraction (Facenet512) 
→ Similarity Matching → Attendance Marking → Database Storage
```

### Training Process
1. Capture multiple face images from different angles
2. Extract 512-dimensional face embeddings
3. Store embeddings in database
4. Use cosine similarity for matching (threshold: 0.6)

## 🔧 Configuration

### Environment Variables (.env)
```env
MONGODB_URI=mongodb://localhost:27017/
DATABASE_NAME=smartattend_db
COLLECTION_NAME=students
THRESHOLD=0.6
```

### Customization
- Adjust recognition threshold in `backend/app.py`
- Modify image capture count in `takeImage.py`
- Change UI theme in `attendance.py` and frontend components

## 📁 Project Structure

```
smartattend/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── recognition.py         # Face recognition logic
│   ├── auth/                  # Authentication routes
│   ├── student/               # Student endpoints
│   └── teacher/               # Teacher endpoints
├── frontend/
│   ├── app/                   # Next.js pages
│   ├── components/            # React components
│   └── public/                # Static assets
├── attendance.py              # Desktop main UI
├── takeImage.py               # Face capture module
├── trainImage.py              # Model training
├── automaticAttedance.py      # Attendance marking
└── show_attendance.py         # View reports
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- OpenCV community for computer vision tools
- DeepFace library for face recognition
- Next.js team for the amazing framework

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Made with ❤️ using Python, AI, and modern web technologies**
