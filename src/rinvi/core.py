"""
Core module for RINVI - Object detection using YOLOv8
"""
import cv2
import torch
from ultralytics import YOLO
import numpy as np
from PIL import Image
import os
import sys
import logging
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rinvi.config import DEFAULT_MODEL, MODELS_DIR, CONFIDENCE_THRESHOLD

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class RinviDetector:
    """Main class for object detection using YOLOv8"""
    
    def __init__(self, model_path=None):
        """
        Initialize the detector
        
        Args:
            model_path (str): Path to the YOLO model file. If None, uses default model.
        """
        if model_path is None:
            # Check if default model exists in models directory
            model_path = os.path.join(MODELS_DIR, DEFAULT_MODEL)
            if not os.path.exists(model_path):
                # Download the model using ultralytics
                logger.info(f"Downloading {DEFAULT_MODEL}...")
                self.model = YOLO(DEFAULT_MODEL)
                # Save to models directory
                os.makedirs(MODELS_DIR, exist_ok=True)
                self.model.save(model_path)
            else:
                self.model = YOLO(model_path)
        else:
            self.model = YOLO(model_path)
            
        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        logger.info(f"Using device: {self.device}")
        self.model.to(self.device)
        
    def detect_image(self, image_path, conf_threshold=CONFIDENCE_THRESHOLD):
        """
        Detect objects in a static image
        
        Args:
            image_path (str): Path to the input image
            conf_threshold (float): Confidence threshold for detections
            
        Returns:
            results: Detection results from YOLO model
        """
        # Run inference
        results = self.model(image_path, conf=conf_threshold)
        return results
    
    def detect_frame(self, frame, conf_threshold=CONFIDENCE_THRESHOLD):
        """
        Detect objects in a video frame
        
        Args:
            frame (np.array): Input frame as numpy array
            conf_threshold (float): Confidence threshold for detections
            
        Returns:
            results: Detection results from YOLO model
        """
        # Run inference
        results = self.model(frame, conf=conf_threshold)
        return results
    
    def draw_detections(self, image, results):
        """
        Draw detection boxes on image
        
        Args:
            image (np.array): Input image
            results: Detection results from YOLO model
            
        Returns:
            np.array: Image with drawn detections
        """
        # Plot results on image
        plotted_image = results[0].plot()
        return plotted_image
    
    def process_video(self, video_path, output_path=None, conf_threshold=CONFIDENCE_THRESHOLD):
        """
        Process a video file and save output with detections
        
        Args:
            video_path (str): Path to input video
            output_path (str): Path to save output video. If None, displays in window
            conf_threshold (float): Confidence threshold for detections
        """
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            raise ValueError(f"Could not open video: {video_path}")
            
        # Get video properties
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        # Initialize video writer if output path is provided
        out = None
        if output_path:
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        frame_count = 0
        while True:
            ret, frame = cap.read()
            if not ret:
                break
                
            # Detect objects in frame
            results = self.detect_frame(frame, conf_threshold)
            
            # Draw detections
            detected_frame = self.draw_detections(frame, results)
            
            # Write frame or display
            if out:
                out.write(detected_frame)
            else:
                cv2.imshow('RINVI Detection', detected_frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
                    
            frame_count += 1
            if frame_count % 30 == 0:
                logger.info(f"Processed {frame_count} frames...")
        
        # Clean up
        cap.release()
        if out:
            out.release()
        cv2.destroyAllWindows()
        
        logger.info(f"Video processing completed. Total frames: {frame_count}")


def load_image(image_path):
    """
    Load an image using OpenCV
    
    Args:
        image_path (str): Path to the image file
        
    Returns:
        np.array: Loaded image
    """
    image = cv2.imread(image_path)
    if image is None:
        raise ValueError(f"Could not load image: {image_path}")
    return image


def save_image(image, output_path):
    """
    Save an image using OpenCV
    
    Args:
        image (np.array): Image to save
        output_path (str): Path to save the image
    """
    cv2.imwrite(output_path, image)
    logger.info(f"Image saved to: {output_path}")