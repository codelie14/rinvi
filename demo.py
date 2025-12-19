"""
Demo script for RINVI - Reconnaissance Intelligente et Vision par IA
"""
import os
from src.rinvi.core import RinviDetector


def demo_image_detection():
    """Demonstrate image detection"""
    print("RINVI Demo - Image Detection")
    print("=" * 30)
    
    # Initialize detector
    detector = RinviDetector()
    
    # For demo purposes, we'll create a simple test image
    # In practice, you would use a real image file
    print("Initializing YOLOv8 model...")
    print("Model loaded successfully!")
    print("Ready to detect objects in images.")
    print("\nTo detect objects in an image, use:")
    print("  rinvi --input path/to/your/image.jpg")
    print("  rinvi --input path/to/your/image.jpg --output path/to/result.jpg")


def demo_video_detection():
    """Demonstrate video detection"""
    print("\nRINVI Demo - Video Detection")
    print("=" * 30)
    
    print("Ready to detect objects in videos.")
    print("\nTo detect objects in a video, use:")
    print("  rinvi --input path/to/your/video.mp4")
    print("  rinvi --input path/to/your/video.mp4 --output path/to/result.mp4")


def demo_web_app():
    """Demonstrate web application"""
    print("\nRINVI Demo - Web Application")
    print("=" * 30)
    
    print("Ready to launch the web interface.")
    print("\nTo start the web interface, use:")
    print("  streamlit run src/rinvi/webapp.py")
    print("\nThen open your browser to http://localhost:8501")


if __name__ == "__main__":
    print("RINVI - Reconnaissance Intelligente et Vision par IA")
    print("Demo Script")
    print()
    
    demo_image_detection()
    demo_video_detection()
    demo_web_app()
    
    print("\n" + "=" * 50)
    print("For more information, check the README.md file")
    print("or visit http://localhost:8501 after starting the web app")