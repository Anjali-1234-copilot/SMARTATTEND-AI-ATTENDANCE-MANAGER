"""
SmartAttend - Image Capture Module
Captures student face images for training
"""

import csv
import os
import cv2
import numpy as np
import pandas as pd
from datetime import datetime
import time


def TakeImage(l1, l2, haarcasecade_path, trainimage_path, message, err_screen, text_to_speech):
    """
    Capture face images for student registration
    
    Args:
        l1: Enrollment number
        l2: Student name
        haarcasecade_path: Path to Haar Cascade classifier
        trainimage_path: Path to save training images
        message: UI message label
        err_screen: Error screen function
        text_to_speech: TTS function
    """
    # Input validation
    if (l1 == "") and (l2 == ""):
        t = '⚠️ Please enter both Enrollment Number and Name.'
        text_to_speech(t)
        message.configure(text=t, fg="#ef4444")
        return
    elif l1 == '':
        t = '⚠️ Please enter your Enrollment Number.'
        text_to_speech(t)
        message.configure(text=t, fg="#ef4444")
        return
    elif l2 == "":
        t = '⚠️ Please enter your Name.'
        text_to_speech(t)
        message.configure(text=t, fg="#ef4444")
        return
    
    # Validate enrollment number (digits only)
    if not l1.isdigit():
        t = '⚠️ Enrollment number must contain only digits.'
        text_to_speech(t)
        message.configure(text=t, fg="#ef4444")
        return
    
    # Validate name (letters and spaces only)
    if not l2.replace(" ", "").isalpha():
        t = '⚠️ Name must contain only letters.'
        text_to_speech(t)
        message.configure(text=t, fg="#ef4444")
        return
    
    try:
        Enrollment = l1
        Name = l2.strip()
        directory = f"{Enrollment}_{Name}"
        path = os.path.join(trainimage_path, directory)
        
        # Check if student already exists
        if os.path.exists(path):
            t = f'⚠️ Student {Name} (ID: {Enrollment}) already registered!'
            text_to_speech(t)
            message.configure(text=t, fg="#f59e0b")
            return
        
        # Create directory for student images
        os.makedirs(path, exist_ok=True)
        
        # Initialize camera
        cam = cv2.VideoCapture(0)
        cam.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        
        if not cam.isOpened():
            t = '❌ Cannot access camera. Please check your camera connection.'
            text_to_speech(t)
            message.configure(text=t, fg="#ef4444")
            return
        
        detector = cv2.CascadeClassifier(haarcasecade_path)
        sampleNum = 0
        max_samples = 60  # Increased for better accuracy
        
        message.configure(text=f"📸 Capturing images... 0/{max_samples}", fg="#3b82f6")
        text_to_speech(f"Starting image capture for {Name}")
        
        start_time = time.time()
        
        while True:
            ret, img = cam.read()
            if not ret:
                break
            
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = detector.detectMultiScale(gray, 1.3, 5, minSize=(100, 100))
            
            for (x, y, w, h) in faces:
                # Draw rectangle around face
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
                
                # Add text overlay
                cv2.putText(img, f"Capturing: {sampleNum}/{max_samples}", 
                           (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                
                sampleNum += 1
                
                # Save face image
                filename = f"{path}/{Name}_{Enrollment}_{sampleNum:03d}.jpg"
                cv2.imwrite(filename, gray[y:y + h, x:x + w])
                
                # Update UI message
                message.configure(text=f"📸 Captured: {sampleNum}/{max_samples}", fg="#10b981")
            
            # Display instructions
            cv2.putText(img, "SmartAttend - Face Capture", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            cv2.putText(img, f"Student: {Name} (ID: {Enrollment})", (10, 70), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(img, "Press 'Q' to quit early", (10, img.shape[0] - 20), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
            
            cv2.imshow("SmartAttend - Capturing Face Images", img)
            
            # Exit conditions
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q') or key == ord('Q'):
                break
            elif sampleNum >= max_samples:
                break
        
        cam.release()
        cv2.destroyAllWindows()
        
        # Check if enough images were captured
        if sampleNum < 30:
            t = f'⚠️ Only {sampleNum} images captured. Please try again for better accuracy.'
            text_to_speech(t)
            message.configure(text=t, fg="#f59e0b")
            return
        
        # Save student details to CSV
        csv_path = "StudentDetails/studentdetails.csv"
        
        # Create CSV with headers if it doesn't exist
        if not os.path.exists(csv_path):
            os.makedirs("StudentDetails", exist_ok=True)
            with open(csv_path, 'w', newline='') as csvFile:
                writer = csv.writer(csvFile)
                writer.writerow(['Enrollment', 'Name', 'Registration_Date'])
        
        # Append student data
        with open(csv_path, 'a', newline='') as csvFile:
            writer = csv.writer(csvFile)
            writer.writerow([Enrollment, Name, datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
        
        elapsed_time = int(time.time() - start_time)
        res = f"✅ {sampleNum} images saved for {Name} (ID: {Enrollment}) in {elapsed_time}s"
        message.configure(text=res, fg="#10b981")
        text_to_speech(f"Successfully registered {Name}. {sampleNum} images captured.")
        
    except FileExistsError:
        t = f"⚠️ Student {Name} (ID: {Enrollment}) already exists in database."
        text_to_speech(t)
        message.configure(text=t, fg="#f59e0b")
    except Exception as e:
        t = f"❌ Error: {str(e)}"
        text_to_speech("An error occurred during image capture.")
        message.configure(text=t, fg="#ef4444")
        print(f"Error in TakeImage: {e}")
