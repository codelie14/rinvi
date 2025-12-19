"""
Configuration file for RINVI application
"""
import os

# Project paths
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODELS_DIR = os.path.join(PROJECT_ROOT, "models")
DATASETS_DIR = os.path.join(PROJECT_ROOT, "datasets")
ASSETS_DIR = os.path.join(PROJECT_ROOT, "assets")

# Model configuration
DEFAULT_MODEL = "yolov8n.pt"  # Lightest YOLOv8 model for integrated GPU
CONFIDENCE_THRESHOLD = 0.5

# Display settings
DISPLAY_WIDTH = 1280
DISPLAY_HEIGHT = 720