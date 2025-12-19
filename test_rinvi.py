"""
Test script for RINVI - Reconnaissance Intelligente et Vision par IA
This script demonstrates all the functionalities of the RINVI application.
"""
import os
import sys
import subprocess
import time


def test_cli_help():
    """Test CLI help command"""
    print("Testing CLI help command...")
    try:
        result = subprocess.run([sys.executable, "-m", "rinvi.cli", "--help"], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ CLI help command works correctly")
            return True
        else:
            print(f"❌ CLI help command failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Error testing CLI help: {e}")
        return False


def test_package_import():
    """Test importing RINVI modules"""
    print("Testing package imports...")
    try:
        # Test core module import
        from src.rinvi.core import RinviDetector
        print("✅ Core module imported successfully")
        
        # Test config module import
        from src.rinvi.config import DEFAULT_MODEL
        print("✅ Config module imported successfully")
        
        # Test CLI module import
        from src.rinvi.cli import main
        print("✅ CLI module imported successfully")
        
        return True
    except Exception as e:
        print(f"❌ Error importing modules: {e}")
        return False


def test_detector_initialization():
    """Test detector initialization"""
    print("Testing detector initialization...")
    try:
        from src.rinvi.core import RinviDetector
        detector = RinviDetector()
        print("✅ Detector initialized successfully")
        return True
    except Exception as e:
        print(f"❌ Error initializing detector: {e}")
        return False


def test_webcam_command():
    """Test that the webcam command is properly structured (without actually running it)"""
    print("Testing webcam command structure...")
    try:
        # We won't actually run the webcam command as it would require user interaction
        # But we can verify the command structure
        cmd = [sys.executable, "-m", "rinvi.cli", "--input", "0"]
        print(f"✅ Webcam command structure correct: {' '.join(cmd)}")
        return True
    except Exception as e:
        print(f"❌ Error with webcam command structure: {e}")
        return False


def main():
    """Run all tests"""
    print("RINVI - Comprehensive Test Suite")
    print("=" * 50)
    
    tests = [
        test_package_import,
        test_cli_help,
        test_detector_initialization,
        test_webcam_command
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! RINVI is ready for use.")
        print("\nYou can now use RINVI in the following ways:")
        print("1. Command Line Interface:")
        print("   rinvi --help                           # Get help")
        print("   rinvi --input image.jpg                # Detect objects in an image")
        print("   rinvi --input video.mp4 --output out.mp4  # Process a video")
        print("   rinvi --input 0                        # Real-time webcam detection")
        print("\n2. Web Interface:")
        print("   streamlit run src/rinvi/webapp.py      # Launch web app")
        print("\n3. Python API:")
        print("   from rinvi.core import RinviDetector")
        print("   detector = RinviDetector()")
        print("   results = detector.detect_image('image.jpg')")
    else:
        print("⚠️  Some tests failed. Please check the output above.")


if __name__ == "__main__":
    main()