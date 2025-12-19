"""
Configuration file for RINVI application
"""
import os

# Project paths
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODELS_DIR = os.path.join(PROJECT_ROOT, "models")
DATASETS_DIR = os.path.join(PROJECT_ROOT, "datasets")
ASSETS_DIR = os.path.join(PROJECT_ROOT, "assets")
RESULTS_DIR = os.path.join(PROJECT_ROOT, "results")

# Model configuration
DEFAULT_MODEL = "yolov8n.pt"  # Lightest YOLOv8 model for integrated GPU
CONFIDENCE_THRESHOLD = 0.5
AVAILABLE_MODELS = [
    "yolov8n.pt",  # Nano - fastest
    "yolov8s.pt",  # Small - balanced
    "yolov8m.pt",  # Medium - more accurate
    "yolov8l.pt",  # Large - most accurate
    "yolov8x.pt"   # Extra large - highest accuracy
]

# Display settings
DISPLAY_WIDTH = 1280
DISPLAY_HEIGHT = 720

# Performance settings
MAX_WORKERS = 4  # For multiprocessing
BATCH_SIZE = 8   # For batch processing

# Logging settings
LOG_LEVEL = "INFO"
LOG_FILE = os.path.join(PROJECT_ROOT, "rinvi.log")