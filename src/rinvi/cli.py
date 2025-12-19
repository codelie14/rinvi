"""
Command Line Interface for RINVI application
"""
import argparse
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import cv2
from rinvi.core import RinviDetector, load_image, save_image
from rinvi.config import CONFIDENCE_THRESHOLD


def main():
    """Main CLI function"""
    parser = argparse.ArgumentParser(description="RINVI - Intelligent Recognition and Computer Vision by AI")
    parser.add_argument("--input", "-i", type=str, required=True, 
                        help="Input image or video file path")
    parser.add_argument("--output", "-o", type=str, 
                        help="Output file path (optional)")
    parser.add_argument("--model", "-m", type=str, 
                        help="Model file path (optional)")
    parser.add_argument("--confidence", "-c", type=float, default=CONFIDENCE_THRESHOLD,
                        help=f"Confidence threshold (default: {CONFIDENCE_THRESHOLD})")
    
    args = parser.parse_args()
    
    # Handle webcam input
    if args.input == "0":
        # Use webcam
        print("Starting webcam detection...")
        detector = RinviDetector(args.model)
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("Error: Could not open webcam")
            return
            
        print("Webcam opened successfully. Press 'q' to quit.")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error: Could not read frame from webcam")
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
        print("Webcam detection ended.")
        return
    
    # Validate input file
    if not os.path.exists(args.input):
        print(f"Error: Input file not found: {args.input}")
        return
    
    # Initialize detector
    try:
        detector = RinviDetector(args.model)
    except Exception as e:
        print(f"Error initializing detector: {e}")
        return
    
    # Process based on file extension
    _, ext = os.path.splitext(args.input.lower())
    
    try:
        if ext in ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']:
            # Process image
            print(f"Processing image: {args.input}")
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
                
            print("Detection completed successfully!")
            
        elif ext in ['.mp4', '.avi', '.mov', '.mkv']:
            # Process video
            print(f"Processing video: {args.input}")
            detector.process_video(args.input, args.output, args.confidence)
            
        else:
            print(f"Unsupported file format: {ext}")
            return
            
    except Exception as e:
        print(f"Error during processing: {e}")


if __name__ == "__main__":
    main()