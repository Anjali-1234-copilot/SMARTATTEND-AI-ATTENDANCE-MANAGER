"""
SmartAttend Setup Script
Automated setup for the attendance management system
"""

import os
import sys
from pathlib import Path


def create_directories():
    """Create all required directories"""
    directories = [
        "TrainingImage",
        "TrainingImageLabel",
        "StudentDetails",
        "Attendance",
        "backend/logs",
    ]
    
    print("📁 Creating directories...")
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"  ✅ {directory}")


def create_csv_files():
    """Create initial CSV files with headers"""
    import csv
    
    print("\n📄 Creating CSV files...")
    
    # Student details CSV
    student_csv = "StudentDetails/studentdetails.csv"
    if not os.path.exists(student_csv):
        with open(student_csv, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Enrollment', 'Name', 'Registration_Date'])
        print(f"  ✅ {student_csv}")
    else:
        print(f"  ⏭️  {student_csv} already exists")


def check_dependencies():
    """Check if required Python packages are installed"""
    print("\n🔍 Checking dependencies...")
    
    required_packages = [
        'cv2',
        'numpy',
        'pandas',
        'PIL',
        'flask',
        'pymongo',
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"  ✅ {package}")
        except ImportError:
            print(f"  ❌ {package} - NOT INSTALLED")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r requirements.txt")
        return False
    
    return True


def create_env_file():
    """Create .env file if it doesn't exist"""
    print("\n🔐 Setting up environment variables...")
    
    if not os.path.exists("backend/.env"):
        with open("backend/.env", 'w') as f:
            f.write("# SmartAttend Environment Configuration\n")
            f.write("MONGODB_URI=mongodb://localhost:27017/\n")
            f.write("DATABASE_NAME=smartattend_db\n")
            f.write("COLLECTION_NAME=students\n")
            f.write("THRESHOLD=0.6\n")
        print("  ✅ Created backend/.env")
    else:
        print("  ⏭️  backend/.env already exists")


def main():
    """Main setup function"""
    print("=" * 60)
    print("🎓 SmartAttend Setup")
    print("=" * 60)
    
    try:
        create_directories()
        create_csv_files()
        create_env_file()
        
        print("\n" + "=" * 60)
        print("✅ Setup completed successfully!")
        print("=" * 60)
        
        print("\n📝 Next steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. For web app, install frontend: cd frontend && npm install")
        print("3. Run desktop app: python attendance.py")
        print("4. Run web app backend: cd backend && python app.py")
        print("5. Run web app frontend: cd frontend && npm run dev")
        
        print("\n📚 Documentation: README.md")
        print("🐛 Issues: Open an issue on GitHub")
        print("\n🎉 Happy coding!")
        
    except Exception as e:
        print(f"\n❌ Setup failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
