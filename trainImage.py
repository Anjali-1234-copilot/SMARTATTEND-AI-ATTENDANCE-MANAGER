"""
SmartAttend - Model Training Module
Trains the face recognition model using captured images
"""

import csv
import os
import cv2
import numpy as np
import pandas as pd
from datetime import datetime
import time
from PIL import Image as PILImage
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def TrainImage(haarcasecade_path, trainimage_path, trainimagelabel_path, message, text_to_speech):
    """
    Train the face recognition model
    
    Args:
        haarcasecade_path: Path to Haar Cascade classifier
        trainimage_path: Path to training images
        trainimagelabel_path: Path to save trained model
        message: UI message label
        text_to_speech: TTS function
    """
    try:
        message.configure(text="🤖 Initializing AI model...", fg="#3b82f6")
        text_to_speech("Starting model training")
        
        start_time = time.time()
        
        # Create recognizer
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        detector = cv2.CascadeClassifier(haarcasecade_path)
        
        # Get images and labels
        message.configure(text="📂 Loading training images...", fg="#3b82f6")
        faces, ids, student_count = getImagesAndLabels(trainimage_path)
        
        if len(faces) == 0:
            t = "❌ No training images found. Please register students first."
            message.configure(text=t, fg="#ef4444")
            text_to_speech(t)
            return
        
        # Train the model
        message.configure(text=f"🧠 Training model with {len(faces)} images...", fg="#3b82f6")
        logger.info(f"Training with {len(faces)} images from {student_count} students")
        
        recognizer.train(faces, np.array(ids))
        
        # Save the trained model
        os.makedirs(os.path.dirname(trainimagelabel_path), exist_ok=True)
        recognizer.save(trainimagelabel_path)
        
        elapsed_time = int(time.time() - start_time)
        
        res = f"✅ Model trained! {len(faces)} images, {student_count} students ({elapsed_time}s)"
        message.configure(text=res, fg="#10b981")
        text_to_speech(f"Model training completed successfully. {student_count} students registered.")
        
        logger.info(f"✅ Model saved to {trainimagelabel_path}")
        
    except Exception as e:
        t = f"❌ Training failed: {str(e)}"
        message.configure(text=t, fg="#ef4444")
        text_to_speech("Model training failed. Please try again.")
        logger.error(f"Training error: {e}")


def getImagesAndLabels(path):
    """
    Extract face images and labels from training directory
    
    Args:
        path: Path to training images directory
    
    Returns:
        tuple: (faces, ids, student_count)
    """
    faces = []
    ids = []
    student_dirs = []
    
    try:
        # Get all student directories
        if not os.path.exists(path):
            logger.warning(f"Training path does not exist: {path}")
            return faces, ids, 0
        
        student_dirs = [d for d in os.listdir(path) if os.path.isdir(os.path.join(path, d))]
        
        if not student_dirs:
            logger.warning("No student directories found")
            return faces, ids, 0
        
        logger.info(f"Found {len(student_dirs)} student directories")
        
        # Process each student directory
        for student_dir in student_dirs:
            student_path = os.path.join(path, student_dir)
            
            # Get all image files
            image_files = [f for f in os.listdir(student_path) 
                          if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
            
            logger.info(f"Processing {len(image_files)} images from {student_dir}")
            
            for image_file in image_files:
                image_path = os.path.join(student_path, image_file)
                
                try:
                    # Open and convert image to grayscale
                    pil_image = PILImage.open(image_path).convert("L")
                    image_np = np.array(pil_image, "uint8")
                    
                    # Extract enrollment ID from filename
                    # Format: Name_EnrollmentID_ImageNumber.jpg
                    parts = image_file.split("_")
                    if len(parts) >= 2:
                        enrollment_id = int(parts[1])
                        faces.append(image_np)
                        ids.append(enrollment_id)
                    
                except Exception as e:
                    logger.warning(f"Error processing {image_file}: {e}")
                    continue
        
        logger.info(f"✅ Loaded {len(faces)} face images from {len(student_dirs)} students")
        
    except Exception as e:
        logger.error(f"Error in getImagesAndLabels: {e}")
    
    return faces, ids, len(student_dirs)
