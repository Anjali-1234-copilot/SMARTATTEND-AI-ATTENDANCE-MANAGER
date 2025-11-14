"""
SmartAttend Utility Functions
Common helper functions used across the application
"""

import os
import csv
import time
import logging
from datetime import datetime
from pathlib import Path
import pandas as pd

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_directories():
    """Create all required directories for the application"""
    directories = [
        "TrainingImage",
        "TrainingImageLabel",
        "StudentDetails",
        "Attendance",
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        logger.info(f"✅ Directory ensured: {directory}")


def get_timestamp():
    """Get current timestamp in formatted string"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_date():
    """Get current date in formatted string"""
    return datetime.now().strftime("%Y-%m-%d")


def get_time():
    """Get current time in formatted string"""
    return datetime.now().strftime("%H:%M:%S")


def save_student_details(enrollment, name, csv_path="StudentDetails/studentdetails.csv"):
    """
    Save student details to CSV file
    
    Args:
        enrollment: Student enrollment number
        name: Student name
        csv_path: Path to CSV file
    """
    try:
        # Create file with headers if it doesn't exist
        if not os.path.exists(csv_path):
            with open(csv_path, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['Enrollment', 'Name'])
        
        # Append student data
        with open(csv_path, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([enrollment, name])
        
        logger.info(f"✅ Student saved: {enrollment} - {name}")
        return True
    except Exception as e:
        logger.error(f"❌ Error saving student: {e}")
        return False


def check_student_exists(enrollment, csv_path="StudentDetails/studentdetails.csv"):
    """
    Check if student already exists in database
    
    Args:
        enrollment: Student enrollment number
        csv_path: Path to CSV file
    
    Returns:
        bool: True if student exists, False otherwise
    """
    try:
        if not os.path.exists(csv_path):
            return False
        
        df = pd.read_csv(csv_path)
        return enrollment in df['Enrollment'].values
    except Exception as e:
        logger.error(f"❌ Error checking student: {e}")
        return False


def get_student_name(enrollment, csv_path="StudentDetails/studentdetails.csv"):
    """
    Get student name by enrollment number
    
    Args:
        enrollment: Student enrollment number
        csv_path: Path to CSV file
    
    Returns:
        str: Student name or None if not found
    """
    try:
        if not os.path.exists(csv_path):
            return None
        
        df = pd.read_csv(csv_path)
        result = df.loc[df['Enrollment'] == enrollment, 'Name']
        return result.values[0] if len(result) > 0 else None
    except Exception as e:
        logger.error(f"❌ Error getting student name: {e}")
        return None


def calculate_attendance_percentage(subject_path):
    """
    Calculate attendance percentage for all students in a subject
    
    Args:
        subject_path: Path to subject attendance folder
    
    Returns:
        DataFrame: Attendance data with percentages
    """
    try:
        from glob import glob
        
        # Get all CSV files for the subject
        csv_files = glob(f"{subject_path}/*.csv")
        
        if not csv_files:
            logger.warning(f"⚠️ No attendance files found in {subject_path}")
            return None
        
        # Read and merge all CSV files
        dfs = [pd.read_csv(f) for f in csv_files]
        merged_df = dfs[0]
        
        for df in dfs[1:]:
            merged_df = merged_df.merge(df, how='outer')
        
        # Fill missing values with 0
        merged_df.fillna(0, inplace=True)
        
        # Calculate attendance percentage
        merged_df['Attendance'] = merged_df.iloc[:, 2:].mean(axis=1) * 100
        merged_df['Attendance'] = merged_df['Attendance'].apply(lambda x: f"{int(round(x))}%")
        
        logger.info(f"✅ Attendance calculated for {len(merged_df)} students")
        return merged_df
        
    except Exception as e:
        logger.error(f"❌ Error calculating attendance: {e}")
        return None


def format_file_size(size_bytes):
    """
    Format file size in human-readable format
    
    Args:
        size_bytes: Size in bytes
    
    Returns:
        str: Formatted size string
    """
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"


def get_system_info():
    """Get system information for diagnostics"""
    import platform
    import psutil
    
    return {
        "platform": platform.system(),
        "platform_version": platform.version(),
        "python_version": platform.python_version(),
        "cpu_count": psutil.cpu_count(),
        "memory_total": format_file_size(psutil.virtual_memory().total),
        "memory_available": format_file_size(psutil.virtual_memory().available),
    }


def validate_enrollment(enrollment):
    """
    Validate enrollment number format
    
    Args:
        enrollment: Enrollment number to validate
    
    Returns:
        bool: True if valid, False otherwise
    """
    return enrollment.isdigit() and len(enrollment) > 0


def validate_name(name):
    """
    Validate student name
    
    Args:
        name: Name to validate
    
    Returns:
        bool: True if valid, False otherwise
    """
    return len(name.strip()) > 0 and name.replace(" ", "").isalpha()


if __name__ == "__main__":
    # Test utilities
    print("🧪 Testing SmartAttend Utilities...")
    create_directories()
    print(f"📅 Current timestamp: {get_timestamp()}")
    print(f"📅 Current date: {get_date()}")
    print(f"⏰ Current time: {get_time()}")
    print("✅ All utilities working correctly!")
