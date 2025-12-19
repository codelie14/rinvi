"""
Model utilities for RINVI - Model management and conversion tools
"""
import os
import logging
from ultralytics import YOLO
from .config import MODELS_DIR, DEFAULT_MODEL

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def list_available_models():
    """
    List all available models in the models directory
    
    Returns:
        list: List of available model files
    """
    if not os.path.exists(MODELS_DIR):
        return []
    
    model_files = []
    for file in os.listdir(MODELS_DIR):
        if file.endswith('.pt') or file.endswith('.onnx'):
            model_files.append(file)
    
    return model_files


def convert_to_onnx(model_path, output_path=None):
    """
    Convert a PyTorch model to ONNX format for better performance
    
    Args:
        model_path (str): Path to the PyTorch model file
        output_path (str): Path to save the ONNX model (optional)
        
    Returns:
        str: Path to the converted ONNX model
    """
    try:
        logger.info(f"Converting model {model_path} to ONNX format...")
        
        # Load the model
        model = YOLO(model_path)
        
        # Generate output path if not provided
        if output_path is None:
            base_name = os.path.splitext(os.path.basename(model_path))[0]
            output_path = os.path.join(MODELS_DIR, f"{base_name}.onnx")
        
        # Export to ONNX
        model.export(format='onnx', save_dir=os.path.dirname(output_path))
        
        logger.info(f"Model converted successfully to {output_path}")
        return output_path
        
    except Exception as e:
        logger.error(f"Error converting model to ONNX: {e}")
        raise


def get_model_info(model_path):
    """
    Get information about a model
    
    Args:
        model_path (str): Path to the model file
        
    Returns:
        dict: Dictionary containing model information
    """
    try:
        logger.info(f"Getting info for model {model_path}")
        
        # Load the model
        model = YOLO(model_path)
        
        # Get model info
        info = {
            'path': model_path,
            'model_type': model.__class__.__name__,
            'task': getattr(model, 'task', 'unknown'),
        }
        
        logger.info(f"Model info: {info}")
        return info
        
    except Exception as e:
        logger.error(f"Error getting model info: {e}")
        raise


def download_model(model_name=DEFAULT_MODEL):
    """
    Download a YOLO model if it doesn't exist
    
    Args:
        model_name (str): Name of the model to download
        
    Returns:
        str: Path to the downloaded model
    """
    try:
        model_path = os.path.join(MODELS_DIR, model_name)
        
        if not os.path.exists(model_path):
            logger.info(f"Downloading model {model_name}...")
            model = YOLO(model_name)
            
            # Create models directory if it doesn't exist
            os.makedirs(MODELS_DIR, exist_ok=True)
            
            # Save the model
            model.save(model_path)
            logger.info(f"Model downloaded and saved to {model_path}")
        else:
            logger.info(f"Model {model_name} already exists at {model_path}")
            
        return model_path
        
    except Exception as e:
        logger.error(f"Error downloading model: {e}")
        raise


def benchmark_model(model_path, device='cpu'):
    """
    Benchmark a model's performance
    
    Args:
        model_path (str): Path to the model file
        device (str): Device to run benchmark on ('cpu' or 'cuda')
        
    Returns:
        dict: Benchmark results
    """
    try:
        logger.info(f"Benchmarking model {model_path} on {device}")
        
        # Load the model
        model = YOLO(model_path)
        model.to(device)
        
        # Run benchmark
        # This is a simplified benchmark - in practice you would run more comprehensive tests
        results = model.benchmarks()
        
        logger.info(f"Benchmark completed: {results}")
        return results
        
    except Exception as e:
        logger.error(f"Error benchmarking model: {e}")
        raise