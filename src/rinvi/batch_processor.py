"""
Batch processor for RINVI - Process multiple images or videos at once
"""
import os
import logging
from pathlib import Path
from .core import RinviDetector, save_image, load_image

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BatchProcessor:
    """Class for batch processing of images and videos"""
    
    def __init__(self, model_path=None, confidence_threshold=0.5):
        """
        Initialize the batch processor
        
        Args:
            model_path (str): Path to the YOLO model file
            confidence_threshold (float): Confidence threshold for detections
        """
        self.detector = RinviDetector(model_path)
        self.confidence_threshold = confidence_threshold
        
    def process_images_directory(self, input_dir, output_dir=None, recursive=False):
        """
        Process all images in a directory
        
        Args:
            input_dir (str): Path to input directory
            output_dir (str): Path to output directory (optional)
            recursive (bool): Whether to process subdirectories recursively
            
        Returns:
            dict: Processing results
        """
        # Create output directory if not provided
        if output_dir is None:
            output_dir = os.path.join(input_dir, "detected")
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Supported image extensions
        image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif'}
        
        # Find all image files
        image_files = []
        if recursive:
            for root, dirs, files in os.walk(input_dir):
                for file in files:
                    if Path(file).suffix.lower() in image_extensions:
                        image_files.append(os.path.join(root, file))
        else:
            for file in os.listdir(input_dir):
                if Path(file).suffix.lower() in image_extensions:
                    image_files.append(os.path.join(input_dir, file))
        
        logger.info(f"Found {len(image_files)} images to process")
        
        # Process each image
        results = {
            'total': len(image_files),
            'processed': 0,
            'failed': 0,
            'output_dir': output_dir
        }
        
        for i, image_path in enumerate(image_files):
            try:
                logger.info(f"Processing image {i+1}/{len(image_files)}: {image_path}")
                
                # Process image
                result = self.detector.detect_image(image_path, self.confidence_threshold)
                
                # Load image and draw detections
                image = load_image(image_path)
                detected_image = self.detector.draw_detections(image, result)
                
                # Save result
                filename = Path(image_path).stem
                extension = Path(image_path).suffix
                output_path = os.path.join(output_dir, f"{filename}_detected{extension}")
                save_image(detected_image, output_path)
                
                results['processed'] += 1
                
            except Exception as e:
                logger.error(f"Failed to process {image_path}: {e}")
                results['failed'] += 1
        
        logger.info(f"Batch processing completed. "
                   f"Processed: {results['processed']}, "
                   f"Failed: {results['failed']}")
        
        return results
    
    def process_videos_directory(self, input_dir, output_dir=None, recursive=False):
        """
        Process all videos in a directory
        
        Args:
            input_dir (str): Path to input directory
            output_dir (str): Path to output directory (optional)
            recursive (bool): Whether to process subdirectories recursively
            
        Returns:
            dict: Processing results
        """
        # Create output directory if not provided
        if output_dir is None:
            output_dir = os.path.join(input_dir, "detected")
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Supported video extensions
        video_extensions = {'.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv'}
        
        # Find all video files
        video_files = []
        if recursive:
            for root, dirs, files in os.walk(input_dir):
                for file in files:
                    if Path(file).suffix.lower() in video_extensions:
                        video_files.append(os.path.join(root, file))
        else:
            for file in os.listdir(input_dir):
                if Path(file).suffix.lower() in video_extensions:
                    video_files.append(os.path.join(input_dir, file))
        
        logger.info(f"Found {len(video_files)} videos to process")
        
        # Process each video
        results = {
            'total': len(video_files),
            'processed': 0,
            'failed': 0,
            'output_dir': output_dir
        }
        
        for i, video_path in enumerate(video_files):
            try:
                logger.info(f"Processing video {i+1}/{len(video_files)}: {video_path}")
                
                # Generate output path
                filename = Path(video_path).stem
                extension = Path(video_path).suffix
                output_path = os.path.join(output_dir, f"{filename}_detected{extension}")
                
                # Process video
                self.detector.process_video(video_path, output_path, self.confidence_threshold)
                
                results['processed'] += 1
                
            except Exception as e:
                logger.error(f"Failed to process {video_path}: {e}")
                results['failed'] += 1
        
        logger.info(f"Batch video processing completed. "
                   f"Processed: {results['processed']}, "
                   f"Failed: {results['failed']}")
        
        return results


def main():
    """Example usage of the batch processor"""
    # This would typically be called from a CLI or another script
    pass


if __name__ == "__main__":
    main()