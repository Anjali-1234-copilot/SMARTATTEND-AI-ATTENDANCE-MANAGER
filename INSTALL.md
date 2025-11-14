# 📦 SmartAttend Installation Guide

Complete installation instructions for all platforms.

## 📋 System Requirements

### Minimum Requirements
- **OS**: Windows 10/11, macOS 10.15+, or Linux (Ubuntu 20.04+)
- **Python**: 3.9 or higher
- **RAM**: 4GB (8GB recommended)
- **Storage**: 2GB free space
- **Camera**: Built-in or USB webcam

### For Web Application
- **Node.js**: 18.0 or higher
- **npm**: 9.0 or higher
- **MongoDB**: 5.0 or higher (local or cloud)

## 🐍 Python Installation

### Windows
1. Download Python from [python.org](https://www.python.org/downloads/)
2. Run installer and **check "Add Python to PATH"**
3. Verify installation:
```bash
python --version
pip --version
```

### macOS
```bash
# Using Homebrew
brew install python@3.9

# Verify
python3 --version
pip3 --version
```

### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3.9 python3-pip python3-venv
python3 --version
pip3 --version
```

## 📥 SmartAttend Installation

### Method 1: Clone from GitHub (Recommended)
```bash
git clone https://github.com/yourusername/smartattend.git
cd smartattend
```

### Method 2: Download ZIP
1. Download ZIP from GitHub
2. Extract to desired location
3. Open terminal in extracted folder

## 🔧 Desktop Application Setup

### Step 1: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

This will install:
- OpenCV (Computer Vision)
- NumPy (Numerical Computing)
- Pandas (Data Processing)
- Pillow (Image Processing)
- pyttsx3 (Text-to-Speech)
- And more...

### Step 3: Run Setup Script
```bash
python setup.py
```

This creates necessary folders and files.

### Step 4: Test Installation
```bash
python attendance.py
```

If the GUI opens, installation is successful! ✅

## 🌐 Web Application Setup

### Backend Setup

1. **Navigate to backend**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Setup environment variables**
```bash
cp .env.example .env
```

Edit `.env` file:
```env
MONGODB_URI=mongodb://localhost:27017/
DATABASE_NAME=smartattend_db
COLLECTION_NAME=students
THRESHOLD=0.6
```

5. **Start backend**
```bash
python app.py
```

Backend runs on `http://localhost:5000`

### Frontend Setup

1. **Install Node.js**
   - Download from [nodejs.org](https://nodejs.org/)
   - Verify: `node --version` and `npm --version`

2. **Navigate to frontend**
```bash
cd frontend
```

3. **Install dependencies**
```bash
npm install
```

4. **Start development server**
```bash
npm run dev
```

Frontend runs on `http://localhost:3000`

## 🗄️ MongoDB Setup

### Option 1: Local MongoDB

**Windows:**
1. Download from [mongodb.com](https://www.mongodb.com/try/download/community)
2. Install with default settings
3. MongoDB runs on `mongodb://localhost:27017/`

**macOS:**
```bash
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb-community
```

**Linux:**
```bash
wget -qO - https://www.mongodb.org/static/pgp/server-5.0.asc | sudo apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/5.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-5.0.list
sudo apt update
sudo apt install -y mongodb-org
sudo systemctl start mongod
```

### Option 2: MongoDB Atlas (Cloud)

1. Create free account at [mongodb.com/cloud/atlas](https://www.mongodb.com/cloud/atlas)
2. Create a cluster
3. Get connection string
4. Update `backend/.env`:
```env
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/smartattend?retryWrites=true&w=majority
```

## 🔍 Verify Installation

### Desktop App
```bash
python attendance.py
```
Should open GUI window ✅

### Backend API
```bash
curl http://localhost:5000/health
```
Should return JSON with status ✅

### Frontend
Open browser: `http://localhost:3000`
Should show landing page ✅

## 🐛 Troubleshooting

### Issue: "No module named 'cv2'"
```bash
pip install opencv-python opencv-contrib-python
```

### Issue: "Camera not found"
- Check camera permissions
- Try different camera index in `config.py`
- Test camera with other apps

### Issue: "MongoDB connection failed"
- Ensure MongoDB is running
- Check connection string in `.env`
- Verify network connectivity

### Issue: "Port already in use"
```bash
# Kill process on port 5000 (backend)
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:5000 | xargs kill -9
```

### Issue: "npm install fails"
```bash
# Clear cache and retry
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

### Issue: "Python version too old"
```bash
# Check version
python --version

# Upgrade Python
# Download latest from python.org
```

## 🔄 Updating SmartAttend

```bash
# Pull latest changes
git pull origin main

# Update Python dependencies
pip install -r requirements.txt --upgrade

# Update Node dependencies
cd frontend
npm update
```

## 🗑️ Uninstallation

### Remove Virtual Environment
```bash
# Deactivate first
deactivate

# Remove folder
rm -rf venv  # macOS/Linux
rmdir /s venv  # Windows
```

### Remove Application
```bash
# Just delete the smartattend folder
rm -rf smartattend  # macOS/Linux
rmdir /s smartattend  # Windows
```

## 📚 Next Steps

After successful installation:

1. ✅ Read [QUICKSTART.md](QUICKSTART.md) for usage guide
2. ✅ Check [README.md](README.md) for full documentation
3. ✅ Register your first student
4. ✅ Start marking attendance!

## 🆘 Still Having Issues?

1. Check [GitHub Issues](https://github.com/yourusername/smartattend/issues)
2. Search for similar problems
3. Create new issue with:
   - Operating system
   - Python version
   - Error message
   - Steps to reproduce

## 🎉 Installation Complete!

You're ready to use SmartAttend! 🚀

---

**SmartAttend** - AI-Powered Attendance Management System
