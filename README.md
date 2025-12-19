# RINVI - Reconnaissance Intelligente et Vision par IA

![RINVI Logo](assets/img/logo.jpg)

*Voir l'invisible, comprendre l'essentiel.*

RINVI is an intelligent object detection application based on computer vision and artificial intelligence. It uses state-of-the-art YOLOv8 models to detect objects in images and videos in real-time.

## Features

- 🚀 Real-time object detection using YOLOv8
- 🖼️ Support for image and video analysis
- 🌐 Web interface with Streamlit
- 💻 Command-line interface for automation
- ⚡ Optimized for integrated GPUs (AMD Radeon Vega)
- 🎛️ Adjustable confidence thresholds
- 📹 Real-time webcam detection
- 📊 Performance metrics and visualization

## Requirements

- Python 3.8+
- PyTorch >= 2.0.0
- OpenCV >= 4.5.0
- Ultralytics YOLOv8 >= 8.0.0
- ONNX Runtime >= 1.14.0
- Streamlit >= 1.20.0
- NumPy >= 1.22.0
- Pillow >= 9.0.0
- Matplotlib >= 3.5.0

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd Rinvi
   ```

2. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. Install RINVI as a package:
   ```bash
   pip install -e .
   ```

## Usage

### Command Line Interface

```bash
# Get help
rinvi --help

# Detect objects in an image
rinvi --input path/to/image.jpg

# Detect objects in a video
rinvi --input path/to/video.mp4 --output path/to/output.mp4

# Real-time object detection using webcam
rinvi --input 0

# Adjust confidence threshold
rinvi --input path/to/image.jpg --confidence 0.7

# Use a custom model
rinvi --input path/to/image.jpg --model path/to/model.pt
```

### Web Interface

Launch the Streamlit web application:

```bash
streamlit run src/rinvi/webapp.py
```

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
├── test_rinvi.py
├── requirements.txt
├── setup.py
├── README.md
└── SUMMARY.md
```

## Models

RINVI supports various YOLOv8 models:

- `yolov8n.pt` - Nano model (fastest, least accurate)
- `yolov8s.pt` - Small model (balanced)
- `yolov8m.pt` - Medium model (more accurate, slower)
- `yolov8l.pt` - Large model (most accurate, slowest)

The default model is `yolov8n.pt` for optimal performance on integrated GPUs.

## Performance Optimization

For AMD Radeon Vega integrated GPUs:

1. Models are automatically converted to ONNX format for better performance
2. The application utilizes ROCm when available
3. Lightweight models are recommended for real-time performance

## Testing

To verify that all components are working correctly, run:

```bash
python test_rinvi.py
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- [Ultralytics YOLOv8](https://docs.ultralytics.com/)
- [PyTorch](https://pytorch.org/)
- [OpenCV](https://opencv.org/)
- [Streamlit](https://streamlit.io/)