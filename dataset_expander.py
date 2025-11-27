"""
Dataset Expansion Module for Cotton Leaf Disease Analysis
"""

import os
import shutil
import json
from datetime import datetime
import hashlib

class DatasetExpander:
    """
    Handles dynamic expansion of the cotton leaf disease dataset
    """
    
    def __init__(self, base_dataset_path="expanded_dataset"):
        """
        Initialize the dataset expander
        
        Args:
            base_dataset_path (str): Path to store expanded dataset
        """
        self.base_dataset_path = base_dataset_path
        self.metadata_file = os.path.join(base_dataset_path, "metadata.json")
        
        # Create directory structure
        self._create_directory_structure()
        
        # Load or create metadata
        self.metadata = self._load_metadata()
    
    def _create_directory_structure(self):
        """
        Create the necessary directory structure for the expanded dataset
        """
        # Create base directory
        os.makedirs(self.base_dataset_path, exist_ok=True)
        
        # Create class directories
        classes = ["bacterial_blight", "curl_virus", "fussarium_wilt", "healthy"]
        for class_name in classes:
            class_dir = os.path.join(self.base_dataset_path, class_name)
            os.makedirs(class_dir, exist_ok=True)
            
            # Create train/val/test splits
            for split in ["train", "val", "test"]:
                split_dir = os.path.join(class_dir, split)
                os.makedirs(split_dir, exist_ok=True)
    
    def _load_metadata(self):
        """
        Load dataset metadata or create new if doesn't exist
        """
        if os.path.exists(self.metadata_file):
            with open(self.metadata_file, 'r') as f:
                return json.load(f)
        else:
            # Create initial metadata
            metadata = {
                "created_at": datetime.now().isoformat(),
                "total_images": 0,
                "class_distribution": {
                    "bacterial_blight": 0,
                    "curl_virus": 0,
                    "fussarium_wilt": 0,
                    "healthy": 0
                },
                "images": []
            }
            self._save_metadata(metadata)
            return metadata
    
    def _save_metadata(self, metadata):
        """
        Save metadata to file
        """
        with open(self.metadata_file, 'w') as f:
            json.dump(metadata, f, indent=2)
    
    def add_image(self, image_path, predicted_class, confidence, user_correction=None):
        """
        Add a new image to the dataset
        
        Args:
            image_path (str): Path to the image file
            predicted_class (str): Predicted disease class
            confidence (float): Prediction confidence
            user_correction (str, optional): User-corrected class if different from prediction
            
        Returns:
            str: Path to the stored image
        """
        # Determine the final class (user correction takes precedence)
        final_class = user_correction if user_correction else predicted_class
        
        # Generate unique filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        hash_object = hashlib.md5(f"{image_path}_{timestamp}".encode())
        unique_id = hash_object.hexdigest()[:12]
        
        # Determine split (80% train, 10% val, 10% test)
        import random
        rand_val = random.random()
        if rand_val < 0.8:
            split = "train"
        elif rand_val < 0.9:
            split = "val"
        else:
            split = "test"
        
        # Create destination path
        dest_dir = os.path.join(self.base_dataset_path, final_class, split)
        filename = f"{final_class}_{unique_id}.jpg"
        dest_path = os.path.join(dest_dir, filename)
        
        # Copy image to dataset
        shutil.copy2(image_path, dest_path)
        
        # Update metadata
        image_info = {
            "id": unique_id,
            "original_path": image_path,
            "stored_path": dest_path,
            "class": final_class,
            "split": split,
            "confidence": confidence,
            "user_corrected": user_correction is not None,
            "added_at": datetime.now().isoformat()
        }
        
        self.metadata["images"].append(image_info)
        self.metadata["total_images"] += 1
        self.metadata["class_distribution"][final_class] += 1
        
        # Save updated metadata
        self._save_metadata(self.metadata)
        
        return dest_path
    
    def get_statistics(self):
        """
        Get dataset statistics
        
        Returns:
            dict: Dataset statistics
        """
        return {
            "total_images": self.metadata["total_images"],
            "class_distribution": self.metadata["class_distribution"],
            "recent_additions": self.metadata["images"][-10:]  # Last 10 additions
        }
    
    def get_images_by_class(self, class_name):
        """
        Get all images for a specific class
        
        Args:
            class_name (str): Disease class name
            
        Returns:
            list: List of image information for the class
        """
        return [img for img in self.metadata["images"] if img["class"] == class_name]

# For testing purposes
if __name__ == "__main__":
    # This would be used for testing
    pass