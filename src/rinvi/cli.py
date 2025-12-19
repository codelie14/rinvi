"""
Command Line Interface for RINVI application
"""
import argparse
import os
import sys
import logging
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import cv2
from rinvi.core import RinviDetector, load_image, save_image
from rinvi.config import CONFIDENCE_THRESHOLD, DEFAULT_MODEL

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    """Main CLI function"""
    parser = argparse.ArgumentParser(description="RINVI - Intelligent Recognition and Computer Vision by AI")
    parser.add_argument("--input", "-i", type=str, 
                        help="Input image or video file path (use '0' for webcam)")
    parser.add_argument("--output", "-o", type=str, 
                        help="Output file path (optional)")
    parser.add_argument("--model", "-m", type=str, 
                        help="Model file path (optional)")
    parser.add_argument("--confidence", "-c", type=float, default=CONFIDENCE_THRESHOLD,
                        help=f"Confidence threshold (default: {CONFIDENCE_THRESHOLD}")
    parser.add_argument("--list-models", "-l", action="store_true",
                        help="List available models")
    parser.add_argument("--verbose", "-v", action="store_true",
                        help="Enable verbose logging")
    
    args = parser.parse_args()
    
    # Set logging level
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    # List models if requested
    if args.list_models:
        print("Available models:")
        print("  yolov8n.pt - Nano model (fastest, least accurate)")
        print("  yolov8s.pt - Small model (balanced)")
        print("  yolov8m.pt - Medium model (more accurate, slower)")
        print("  yolov8l.pt - Large model (most accurate, slowest)")
        print("  yolov8x.pt - Extra large model (highest accuracy, slowest)")
        print(f"\nDefault model: {DEFAULT_MODEL}")
        return
    
    # Validate that input is provided
    if not args.input:
        parser.error("the following arguments are required: --input/-i")
    
    # Handle webcam input
    if args.input == "0":
        # Use webcam
        logger.info("Starting webcam detection...")
        detector = RinviDetector(args.model)
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("Error: Could not open webcam")
            return
            
        logger.info("Webcam opened successfully. Press 'q' to quit.")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                logger.error("Error: Could not read frame from webcam")
                break
                
            # Detect objects in frame
            results = detector.detect_frame(frame, args.confidence)
            
            # Draw detections
            detected_frame = detector.draw_detections(frame, results)
            
            # Display frame
            cv2.imshow('RINVI - Webcam Detection', detected_frame)
            
            # Exit on 'q' key press
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
                
        # Clean up
        cap.release()
        cv2.destroyAllWindows()
        logger.info("Webcam detection ended.")
        return
    
    # Validate input file
    if not os.path.exists(args.input):
        logger.error(f"Error: Input file not found: {args.input}")
        return
    
    # Initialize detector
    try:
        detector = RinviDetector(args.model)
    except Exception as e:
        logger.error(f"Error initializing detector: {e}")
        return
    
    # Process based on file extension
    _, ext = os.path.splitext(args.input.lower())
    
    try:
        if ext in ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']:
            # Process image
            logger.info(f"Processing image: {args.input}")
            results = detector.detect_image(args.input, args.confidence)
            
            # Load image and draw detections
            image = load_image(args.input)
            detected_image = detector.draw_detections(image, results)
            
            # Save or display result
            if args.output:
                save_image(detected_image, args.output)
            else:
                output_path = args.input.replace(ext, f"_detected{ext}")
                save_image(detected_image, output_path)
                
            logger.info("Detection completed successfully!")
            
        elif ext in ['.mp4', '.avi', '.mov', '.mkv']:
            # Process video
            logger.info(f"Processing video: {args.input}")
            detector.process_video(args.input, args.output, args.confidence)
            
        else:
            logger.error(f"Unsupported file format: {ext}")
            return
            
    except Exception as e:
        logger.error(f"Error during processing: {e}")


if __name__ == "__main__":
    main()