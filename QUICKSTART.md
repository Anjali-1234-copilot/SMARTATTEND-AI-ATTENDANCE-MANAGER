# 🚀 SmartAttend Quick Start Guide

Get up and running with SmartAttend in 5 minutes!

## 📋 Prerequisites

- Python 3.9 or higher
- Webcam
- 8GB RAM (recommended)
- Node.js 18+ (for web app only)

## 🎯 Option 1: Desktop Application (Fastest)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run Setup
```bash
python setup.py
```

### Step 3: Launch Application
```bash
python attendance.py
```

That's it! The desktop app is now running.

## 🌐 Option 2: Web Application

### Backend Setup

1. **Navigate to backend folder**
```bash
cd backend
```

2. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

3. **Create environment file**
```bash
cp .env.example .env
```

4. **Edit .env file** (optional - defaults work for local development)
```env
MONGODB_URI=mongodb://localhost:27017/
DATABASE_NAME=smartattend_db
COLLECTION_NAME=students
THRESHOLD=0.6
```

5. **Start backend server**
```bash
python app.py
```

Backend will run on `http://localhost:5000`

### Frontend Setup

1. **Open new terminal and navigate to frontend**
```bash
cd frontend
```

2. **Install Node dependencies**
```bash
npm install
```

3. **Start development server**
```bash
npm run dev
```

Frontend will run on `http://localhost:3000`

## 📸 First Time Usage

### Register Your First Student

1. Click **"Register Student"** button
2. Enter Enrollment Number (digits only)
3. Enter Student Name (letters only)
4. Click **"Capture Face"** - Look at camera for 10 seconds
5. Click **"Train Model"** - Wait for training to complete

### Mark Attendance

1. Click **"Mark Attendance"** button
2. Enter subject name (e.g., "Mathematics")
3. System will recognize faces for 20 seconds
4. Attendance automatically saved!

### View Reports

1. Click **"View Reports"** button
2. Enter subject name
3. View attendance percentage for all students

## 🎓 Usage Tips

### For Best Results:
- ✅ Good lighting conditions
- ✅ Face the camera directly
- ✅ Remove glasses if possible
- ✅ Neutral expression
- ✅ Capture from multiple angles

### Avoid:
- ❌ Poor lighting
- ❌ Extreme angles
- ❌ Covering face
- ❌ Moving too fast during capture

## 🔧 Troubleshooting

### Camera Not Working
```bash
# Check camera permissions
# Try different camera index in config.py
CAMERA_INDEX = 1  # Try 0, 1, 2, etc.
```

### Model Training Fails
```bash
# Ensure you have captured images first
# Check TrainingImage folder has student folders
# Each folder should have 30+ images
```

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### MongoDB Connection Error (Web App)
```bash
# Install MongoDB locally or use MongoDB Atlas
# Update MONGODB_URI in backend/.env
```

## 📊 Project Structure

```
smartattend/
├── attendance.py          # Main desktop app
├── takeImage.py          # Face capture module
├── trainImage.py         # Model training
├── automaticAttedance.py # Attendance marking
├── show_attendance.py    # View reports
├── config.py             # Configuration
├── utils.py              # Utility functions
├── backend/              # Web app backend
│   ├── app.py           # Flask server
│   └── ...
└── frontend/            # Web app frontend
    ├── app/            # Next.js pages
    └── ...
```

## 🎯 Next Steps

1. **Customize**: Edit `config.py` for your preferences
2. **Add Students**: Register multiple students
3. **Test**: Try marking attendance
4. **Export**: Generate attendance reports
5. **Deploy**: Deploy web app to production

## 📚 Learn More

- Full documentation: [README.md](README.md)
- Contributing: [CONTRIBUTING.md](CONTRIBUTING.md)
- Changelog: [CHANGELOG.md](CHANGELOG.md)

## 🆘 Need Help?

- Check [README.md](README.md) for detailed documentation
- Open an issue on GitHub
- Check existing issues for solutions

## 🎉 You're All Set!

Start marking attendance with AI! 🚀

---

**SmartAttend** - Making attendance management intelligent and effortless.
