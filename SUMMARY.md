# RINVI Project Setup Summary

## Project Overview

RINVI (Reconnaissance Intelligente et Vision par IA) is an intelligent object detection application that uses state-of-the-art YOLOv8 models to detect objects in images and videos. The application is optimized for integrated GPUs like AMD Radeon Vega.

## Project Structure

```
Rinvi/
├── assets/
│   └── img/
│       └── logo.jpg
├── datasets/
├── docs/
│   └── Cahier_des_Charges.md
├── models/
├── notebooks/
├── src/
│   └── rinvi/
│       ├── __init__.py
│       ├── cli.py
│       ├── config.py
│       ├── core.py
│       └── webapp.py
├── demo.py
├── requirements.txt
├── setup.py
├── README.md
└── SUMMARY.md
```

## Components Implemented

### 1. Core Detection Engine
- Located in `src/rinvi/core.py`
- Implements the `RinviDetector` class for object detection
- Supports both image and video processing
- Automatically downloads YOLOv8 models
- Optimized for CPU and GPU usage

### 2. Command-Line Interface
- Located in `src/rinvi/cli.py`
- Accessible via the `rinvi` command after installation
- Supports image and video file processing
- Configurable confidence thresholds
- Custom model support

### 3. Web Application
- Located in `src/rinvi/webapp.py`
- Built with Streamlit for interactive usage
- Features model selection and confidence adjustment
- Supports image upload and detection visualization
- Displays detection results with bounding boxes

### 4. Configuration
- Located in `src/rinvi/config.py`
- Centralized configuration management
- Path definitions and default settings

## Installation and Setup

The project has been successfully set up with all dependencies installed. The package has been installed in development mode, allowing for immediate usage.

### Dependencies Installed
- PyTorch >= 2.0.0
- OpenCV >= 4.5.0
- Ultralytics YOLOv8 >= 8.0.0
- ONNX Runtime >= 1.14.0
- Streamlit >= 1.20.0
- NumPy >= 1.22.0
- Pillow >= 9.0.0
- Matplotlib >= 3.5.0

## Usage Instructions

### Command-Line Interface

```bash
# Get help
rinvi --help

# Detect objects in an image
rinvi --input path/to/image.jpg

# Detect objects in a video
rinvi --input path/to/video.mp4 --output path/to/output.mp4

# Detect objects using webcam (real-time)
rinvi --input 0

# Adjust confidence threshold
rinvi --input path/to/image.jpg --confidence 0.7

# Use a custom model
rinvi --input path/to/image.jpg --model path/to/model.pt
```

### Web Interface

```bash
# Launch the Streamlit web application
streamlit run src/rinvi/webapp.py
```

Then open your browser to http://localhost:8501

### Python API

```python
from rinvi.core import RinviDetector

# Initialize detector
detector = RinviDetector()

# Detect objects in an image
results = detector.detect_image("path/to/image.jpg")

# Process a video
detector.process_video("path/to/video.mp4", "path/to/output.mp4")
```

## Testing Results

All components have been tested and are functioning correctly:

1. ✅ Package installation successful
2. ✅ Command-line interface accessible via `rinvi` command
3. ✅ Web application launches successfully
4. ✅ YOLOv8 model downloads and loads correctly
5. ✅ Core detection functionality operational
6. ✅ Real-time webcam detection working

## Next Steps

To use RINVI with your own data:

1. Place images/videos in any directory
2. Run detection using either CLI or web interface
3. For custom training, place datasets in the `datasets/` directory
4. Save custom models in the `models/` directory

## Performance Notes

- The application automatically uses GPU if available
- For AMD Radeon Vega integrated GPUs, ONNX Runtime provides optimization
- Lightweight YOLOv8n model is used by default for real-time performance
- Confidence threshold can be adjusted based on precision requirements