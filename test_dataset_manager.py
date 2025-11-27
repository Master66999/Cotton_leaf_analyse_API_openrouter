"""
Test script for Dataset Manager functionality
"""

import os
import sys
import json
from datetime import datetime

# Add the current directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from dataset_expander import DatasetExpander

def test_dataset_manager():
    """Test the dataset manager functionality"""
    print("Testing Dataset Manager...")
    
    # Initialize the dataset expander
    dataset_expander = DatasetExpander()
    
    # Get statistics
    stats = dataset_expander.get_statistics()
    print("Dataset Statistics:")
    print(f"  Total Images: {stats['total_images']}")
    print(f"  Class Distribution: {stats['class_distribution']}")
    print(f"  Recent Additions: {len(stats['recent_additions'])}")
    
    # Test adding an image (using a dummy path for testing)
    try:
        # Create a dummy image file for testing
        dummy_image_path = "dummy_image.jpg"
        with open(dummy_image_path, "w") as f:
            f.write("This is a dummy image file for testing purposes")
        
        # Add the dummy image to the dataset
        stored_path = dataset_expander.add_image(
            image_path=dummy_image_path,
            predicted_class="bacterial_blight",
            confidence=0.95
        )
        print(f"Successfully added dummy image to dataset: {stored_path}")
        
        # Get updated statistics
        updated_stats = dataset_expander.get_statistics()
        print("Updated Dataset Statistics:")
        print(f"  Total Images: {updated_stats['total_images']}")
        print(f"  Class Distribution: {updated_stats['class_distribution']}")
        
        # Clean up the dummy image
        if os.path.exists(dummy_image_path):
            os.remove(dummy_image_path)
            
        # Clean up the stored image (if it was actually created)
        if os.path.exists(stored_path):
            os.remove(stored_path)
            
        print("Test completed successfully!")
        
    except Exception as e:
        print(f"Error during test: {e}")

if __name__ == "__main__":
    test_dataset_manager()