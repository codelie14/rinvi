"""
Web application interface for RINVI using Streamlit
"""
import streamlit as st
import cv2
import numpy as np
from PIL import Image
import tempfile
import os
import sys
import logging
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rinvi.core import RinviDetector
from rinvi.config import CONFIDENCE_THRESHOLD, ASSETS_DIR
from rinvi.model_utils import list_available_models, get_model_info

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_logo():
    """Load the RINVI logo"""
    logo_path = os.path.join(ASSETS_DIR, "img", "logo.jpg")
    if os.path.exists(logo_path):
        return Image.open(logo_path)
    return None


def main():
    """Main Streamlit application"""
    st.set_page_config(
        page_title="RINVI - Intelligent Recognition and Computer Vision",
        page_icon="👁️",
        layout="wide"
    )
    
    # Load logo
    logo = load_logo()
    
    # Header
    col1, col2 = st.columns([1, 3])
    with col1:
        if logo:
            st.image(logo, width=100)
    with col2:
        st.title("RINVI")
        st.subheader("Reconnaissance Intelligente et Vision par IA")
    
    st.markdown("---")
    
    # Sidebar
    st.sidebar.header("Settings")
    
    # Model selection
    model_option = st.sidebar.selectbox(
        "Select Model",
        ["YOLOv8 Nano (Fast)", "YOLOv8 Small", "YOLOv8 Medium"]
    )
    
    # Map selection to actual model names
    model_map = {
        "YOLOv8 Nano (Fast)": "yolov8n.pt",
        "YOLOv8 Small": "yolov8s.pt",
        "YOLOv8 Medium": "yolov8m.pt"
    }
    
    selected_model = model_map[model_option]
    
    # Confidence threshold
    confidence = st.sidebar.slider(
        "Confidence Threshold",
        min_value=0.0,
        max_value=1.0,
        value=CONFIDENCE_THRESHOLD,
        step=0.05
    )
    
    # Detection mode
    mode = st.sidebar.radio(
        "Detection Mode",
        ["Single Image", "Video File", "Real-time (Webcam)"]
    )
    
    # Model information
    if st.sidebar.checkbox("Show Model Info"):
        try:
            model_info = get_model_info(selected_model)
            st.sidebar.subheader("Model Information")
            for key, value in model_info.items():
                st.sidebar.write(f"{key}: {value}")
        except Exception as e:
            st.sidebar.error(f"Error getting model info: {e}")
    
    # Available models
    if st.sidebar.checkbox("Show Available Models"):
        try:
            available_models = list_available_models()
            st.sidebar.subheader("Available Models")
            for model in available_models:
                st.sidebar.write(f"- {model}")
        except Exception as e:
            st.sidebar.error(f"Error listing models: {e}")
    
    # Main content
    st.header("Object Detection")
    
    try:
        # Initialize detector
        detector = RinviDetector(selected_model)
        
        if mode == "Single Image":
            st.subheader("Upload an Image")
            uploaded_file = st.file_uploader(
                "Choose an image file",
                type=["jpg", "jpeg", "png", "bmp"]
            )
            
            if uploaded_file is not None:
                # Process image
                image = Image.open(uploaded_file)
                st.image(image, caption="Original Image", use_column_width=True)
                
                # Convert PIL image to OpenCV format
                opencv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
                
                # Run detection
                with st.spinner("Detecting objects..."):
                    results = detector.detect_frame(opencv_image, confidence)
                    detected_image = detector.draw_detections(opencv_image, results)
                
                # Convert back to PIL format for display
                detected_image_rgb = cv2.cvtColor(detected_image, cv2.COLOR_BGR2RGB)
                detected_pil_image = Image.fromarray(detected_image_rgb)
                
                st.image(
                    detected_pil_image,
                    caption="Detected Objects",
                    use_column_width=True
                )
                
                # Display detection info
                detections = results[0].boxes
                if len(detections) > 0:
                    st.success(f"Found {len(detections)} objects!")
                    
                    # Show detection details
                    class_names = results[0].names
                    for i, box in enumerate(detections):
                        cls_id = int(box.cls[0])
                        conf = float(box.conf[0])
                        class_name = class_names[cls_id]
                        st.write(f"{i+1}. {class_name} (Confidence: {conf:.2f})")
                else:
                    st.info("No objects detected.")
        
        elif mode == "Video File":
            st.subheader("Upload a Video")
            uploaded_file = st.file_uploader(
                "Choose a video file",
                type=["mp4", "avi", "mov"]
            )
            
            if uploaded_file is not None:
                # Save uploaded video to temporary file
                tfile = tempfile.NamedTemporaryFile(delete=False)
                tfile.write(uploaded_file.read())
                tfile.close()
                
                # Process video
                with st.spinner("Processing video..."):
                    cap = cv2.VideoCapture(tfile.name)
                    
                    # Get first frame for display
                    ret, frame = cap.read()
                    if ret:
                        st.image(frame, caption="First Frame", channels="BGR")
                    
                    cap.release()
                
                st.info("Video processing is available in the command line version.")
                st.code(f"python -m rinvi.cli --input {uploaded_file.name}", language="bash")
        
        elif mode == "Real-time (Webcam)":
            st.subheader("Real-time Detection")
            st.info("Real-time webcam detection is available in the command line version.")
            st.code("python -m rinvi.cli --input 0", language="bash")
            
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        st.info("Make sure all required packages are installed and your camera is accessible.")
    
    # Footer
    st.markdown("---")
    st.markdown("**RINVI** - *Voir l'invisible, comprendre l'essentiel.*")


if __name__ == "__main__":
    main()