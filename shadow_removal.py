"""
Shadow Removal Module for Cotton Leaf Images
"""

import cv2
import numpy as np
from PIL import Image
import os

def remove_shadow(image_path):
    """
    Remove shadows from cotton leaf images using illumination correction
    """
    # Read the image
    img = cv2.imread(image_path)
    
    # Convert to RGB (OpenCV uses BGR)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Convert to LAB color space
    lab = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2LAB)
    
    # Split the LAB channels
    l, a, b = cv2.split(lab)
    
    # Apply CLAHE to the L-channel
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    cl = clahe.apply(l)
    
    # Merge the CLAHE enhanced L-channel with the a and b channel
    limg = cv2.merge((cl,a,b))
    
    # Convert back to RGB
    enhanced_img = cv2.cvtColor(limg, cv2.COLOR_LAB2RGB)
    
    # Save the enhanced image
    enhanced_path = image_path.replace('.', '_enhanced.')
    Image.fromarray(enhanced_img).save(enhanced_path)
    
    return enhanced_path

def advanced_shadow_removal(image_path):
    """
    Advanced shadow removal using Retinex algorithm
    """
    # Read the image
    img = cv2.imread(image_path)
    
    # Convert to float
    img = np.float64(img) + 1.0
    
    # Apply Retinex algorithm
    img_retinex = single_scale_retinex(img, 150)
    
    # Normalize
    img_retinex = np.uint8(normalize_image(img_retinex))
    
    # Save the enhanced image
    enhanced_path = image_path.replace('.', '_retinex.')
    cv2.imwrite(enhanced_path, img_retinex)
    
    return enhanced_path

def single_scale_retinex(img, sigma):
    """
    Single Scale Retinex algorithm
    """
    retinex = np.log10(img) - np.log10(cv2.GaussianBlur(img, (0, 0), sigma))
    return retinex

def normalize_image(img):
    """
    Normalize image to 0-255 range
    """
    img = (img - np.min(img)) / (np.max(img) - np.min(img)) * 255
    return img

def preprocess_image_for_analysis(image_path):
    """
    Complete preprocessing pipeline: shadow removal and enhancement
    """
    # First try advanced shadow removal
    try:
        enhanced_path = advanced_shadow_removal(image_path)
        return enhanced_path
    except Exception as e:
        print(f"Advanced shadow removal failed: {e}")
        # Fallback to basic shadow removal
        try:
            enhanced_path = remove_shadow(image_path)
            return enhanced_path
        except Exception as e:
            print(f"Basic shadow removal failed: {e}")
            # Return original image if both methods fail
            return image_path

# For testing purposes
if __name__ == "__main__":
    # This would be used for testing
    pass