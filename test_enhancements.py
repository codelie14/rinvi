"""
Test script for RINVI enhancements
This script tests the new features and improvements added to the RINVI project.
"""
import os
import sys
import subprocess
import logging
from src.rinvi.model_utils import list_available_models, download_model
from src.rinvi.config import DEFAULT_MODEL, MODELS_DIR

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def test_model_utilities():
    """Test model utilities functions"""
    print("Testing model utilities...")
    
    try:
        # Test listing available models
        models = list_available_models()
        print(f"✅ Available models: {models}")
        
        # Test downloading a model
        model_path = download_model(DEFAULT_MODEL)
        print(f"✅ Model downloaded to: {model_path}")
        
        return True
    except Exception as e:
        print(f"❌ Error testing model utilities: {e}")
        return False


def test_batch_processor_import():
    """Test importing batch processor"""
    print("Testing batch processor import...")
    
    try:
        from src.rinvi.batch_processor import BatchProcessor
        print("✅ BatchProcessor imported successfully")
        return True
    except Exception as e:
        print(f"❌ Error importing BatchProcessor: {e}")
        return False


def test_cli_enhancements():
    """Test CLI enhancements"""
    print("Testing CLI enhancements...")
    
    try:
        # Test list models option
        result = subprocess.run([sys.executable, "-m", "rinvi.cli", "--list-models"], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ CLI --list-models works correctly")
        else:
            print(f"❌ CLI --list-models failed: {result.stderr}")
            return False
            
        # Test help with new options
        result = subprocess.run([sys.executable, "-m", "rinvi.cli", "--help"], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0 and "--list-models" in result.stdout:
            print("✅ CLI help includes new options")
        else:
            print("❌ CLI help missing new options")
            return False
            
        return True
    except Exception as e:
        print(f"❌ Error testing CLI enhancements: {e}")
        return False


def test_config_enhancements():
    """Test config enhancements"""
    print("Testing config enhancements...")
    
    try:
        from src.rinvi.config import AVAILABLE_MODELS, RESULTS_DIR, LOG_LEVEL
        
        # Check that new config options exist
        assert isinstance(AVAILABLE_MODELS, list), "AVAILABLE_MODELS should be a list"
        assert os.path.exists(RESULTS_DIR), "RESULTS_DIR should exist"
        assert LOG_LEVEL in ["DEBUG", "INFO", "WARNING", "ERROR"], "LOG_LEVEL should be valid"
        
        print("✅ Config enhancements verified")
        return True
    except Exception as e:
        print(f"❌ Error testing config enhancements: {e}")
        return False


def main():
    """Run all enhancement tests"""
    print("RINVI - Enhancement Test Suite")
    print("=" * 50)
    
    tests = [
        test_config_enhancements,
        test_model_utilities,
        test_batch_processor_import,
        test_cli_enhancements
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"Enhancement Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All enhancement tests passed!")
        print("\nNew features available:")
        print("1. Enhanced CLI with --list-models option")
        print("2. Model utilities for management and conversion")
        print("3. Batch processing capabilities")
        print("4. Improved configuration options")
        print("5. Better logging throughout the application")
    else:
        print("⚠️  Some enhancement tests failed. Please check the output above.")


if __name__ == "__main__":
    main()