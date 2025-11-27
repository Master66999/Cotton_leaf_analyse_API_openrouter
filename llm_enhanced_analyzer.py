"""
Enhanced LLM Analyzer for Cotton Leaf Disease Analysis
Provides advanced prevention methods and recovery suggestions using LLM
"""

import torch
import json
import random
from PIL import Image
import requests
from io import BytesIO
import os
import traceback

# Only import transformers if it's available
try:
    from transformers import AutoModel, AutoTokenizer, AutoProcessor
    TRANSFORMERS_AVAILABLE = True
except (ImportError, KeyboardInterrupt) as e:
    TRANSFORMERS_AVAILABLE = False
    print("ℹ️  Transformers library not available. Enhanced LLM features will be disabled.")
    print("   To enable enhanced LLM features, install transformers: pip install transformers")
    print(f"   Error: {str(e)[:100]}...")

class EnhancedLLMAnalyzer:
    """
    Enhanced LLM Analyzer that provides advanced prevention methods and recovery suggestions
    """
    
    def __init__(self, model_name="microsoft/Florence-2-base"):
        """
        Initialize the enhanced LLM analyzer
        """
        # Check if we're in a testing environment
        if os.environ.get('FLASK_ENV') == 'testing':
            self.model = None
            self.tokenizer = None
            self.processor = None
            print("Enhanced LLM Analyzer initialized in testing mode!")
            return
            
        # Check if transformers is available
        if not TRANSFORMERS_AVAILABLE:
            print("⚠️  Enhanced LLM features disabled - transformers library not installed or not working")
            self.model = None
            self.tokenizer = None
            self.processor = None
            return
            
        try:
            # Load pre-trained vision-language model
            print(f"🔧 Loading model: {model_name} (this may take a few minutes on first run)")
            self.model = AutoModel.from_pretrained(
                model_name, 
                trust_remote_code=True,
                low_cpu_mem_usage=True
            )
            self.tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
            self.processor = AutoProcessor.from_pretrained(model_name, trust_remote_code=True)
            
            # Set model to evaluation mode
            self.model.eval()
            
            print("✅ Enhanced LLM Analyzer initialized successfully!")
        except (Exception, KeyboardInterrupt) as e:
            print(f"ℹ️  Enhanced LLM features disabled - model loading failed: {str(e)[:80]}...")
            print("   The application will continue to work with standard analysis features.")
            print("   To enable enhanced LLM features:")
            print("   1. Ensure you have sufficient disk space (~5GB free)")
            print("   2. Check your internet connection")
            print("   3. Try restarting the application")
            self.model = None
            self.tokenizer = None
            self.processor = None
    
    def generate_recovery_suggestions(self, disease_class, confidence, image_path=None):
        """
        Generate enhanced recovery suggestions using LLM
        
        Args:
            disease_class (str): The identified disease class
            confidence (float): Confidence level of the prediction
            image_path (str, optional): Path to the image for analysis
            
        Returns:
            list: Enhanced recovery suggestions
        """
        # Base recovery suggestions from database
        base_suggestions = {
            "bacterial_blight": [
                "Remove and destroy infected plant parts immediately to prevent spread",
                "Apply copper-based bactericides as a preventive measure",
                "Ensure proper spacing between plants for better air circulation",
                "Avoid overhead irrigation to reduce leaf wetness",
                "Rotate crops with non-host plants to break disease cycle"
            ],
            "curl_virus": [
                "Control whitefly populations with appropriate insecticides",
                "Remove and destroy infected plants to prevent virus spread",
                "Plant resistant varieties when available in your region",
                "Use reflective mulches to repel whiteflies from plants",
                "Maintain field hygiene by removing weed hosts"
            ],
            "fussarium_wilt": [
                "Remove and destroy infected plants immediately",
                "Improve soil drainage to reduce fungal growth",
                "Apply beneficial fungi like Trichoderma as a soil treatment",
                "Use soil fumigants in severely infested fields",
                "Plant resistant varieties to reduce future infections"
            ],
            "healthy": [
                "Continue with regular care practices including proper watering",
                "Maintain balanced fertilization program",
                "Monitor for pests and diseases regularly",
                "Ensure proper spacing for air circulation",
                "Follow recommended planting and harvesting schedules"
            ]
        }
        
        # If LLM is available and image path is provided, enhance suggestions
        if self.model and image_path:
            try:
                # Load image
                image = Image.open(image_path)
                
                # Create specific prompt for recovery suggestions
                prompt = f"<MORE_DETAILED_CAPTION> Provide detailed recovery steps for cotton plants with {disease_class.replace('_', ' ')} disease at {confidence}% confidence level. Include specific products, timing, and application methods."
                
                # Process with model
                inputs = self.processor(text=prompt, images=image, return_tensors="pt")
                
                # Generate enhanced suggestions
                with torch.no_grad():
                    outputs = self.model.generate(
                        input_ids=inputs["input_ids"],
                        pixel_values=inputs["pixel_values"],
                        max_new_tokens=300,
                        num_beams=3,
                        do_sample=True,
                        temperature=0.7
                    )
                
                # Decode output
                generated_text = self.processor.batch_decode(outputs, skip_special_tokens=True)[0]
                
                # Parse the enhanced suggestions
                enhanced_suggestions = self._parse_suggestions(generated_text)
                
                # Combine base and enhanced suggestions
                combined_suggestions = self._combine_suggestions(
                    base_suggestions.get(disease_class, []), 
                    enhanced_suggestions
                )
                
                return combined_suggestions
                
            except (Exception, KeyboardInterrupt) as e:
                print(f"LLM enhancement failed: {e}. Using base suggestions.")
                return base_suggestions.get(disease_class, [])
        else:
            # Return base suggestions if LLM not available or no image
            return base_suggestions.get(disease_class, [])
    
    def generate_prevention_methods(self, disease_class, confidence, image_path=None):
        """
        Generate enhanced prevention methods using LLM
        
        Args:
            disease_class (str): The identified disease class
            confidence (float): Confidence level of the prediction
            image_path (str, optional): Path to the image for analysis
            
        Returns:
            list: Enhanced prevention methods
        """
        # Base prevention methods from database
        base_prevention = {
            "bacterial_blight": [
                "Use certified disease-free seeds for planting",
                "Practice crop rotation with non-host crops",
                "Maintain field sanitation by removing plant debris",
                "Apply preventive copper-based sprays during high-risk periods",
                "Avoid working in fields when leaves are wet"
            ],
            "curl_virus": [
                "Plant virus-resistant cotton varieties",
                "Control whitefly vectors with integrated pest management",
                "Use certified seeds from reputable sources",
                "Maintain field sanitation to remove alternate hosts",
                "Monitor and control weeds that harbor whiteflies"
            ],
            "fussarium_wilt": [
                "Plant resistant varieties adapted to your region",
                "Practice long crop rotations (4+ years) with non-host crops",
                "Maintain soil health through organic matter addition",
                "Avoid planting in fields with known Fusarium infestations",
                "Use soil solarization in severely infested areas"
            ],
            "healthy": [
                "Maintain good agricultural practices throughout the season",
                "Implement proper irrigation scheduling",
                "Follow balanced fertilization programs",
                "Regular monitoring for early disease detection",
                "Keep detailed records of field activities and observations"
            ]
        }
        
        # If LLM is available and image path is provided, enhance prevention methods
        if self.model and image_path:
            try:
                # Load image
                image = Image.open(image_path)
                
                # Create specific prompt for prevention methods
                prompt = f"<MORE_DETAILED_CAPTION> Provide detailed prevention strategies for cotton plants to avoid {disease_class.replace('_', ' ')} disease. Include cultural, biological, and chemical methods with specific timing."
                
                # Process with model
                inputs = self.processor(text=prompt, images=image, return_tensors="pt")
                
                # Generate enhanced prevention methods
                with torch.no_grad():
                    outputs = self.model.generate(
                        input_ids=inputs["input_ids"],
                        pixel_values=inputs["pixel_values"],
                        max_new_tokens=300,
                        num_beams=3,
                        do_sample=True,
                        temperature=0.7
                    )
                
                # Decode output
                generated_text = self.processor.batch_decode(outputs, skip_special_tokens=True)[0]
                
                # Parse the enhanced prevention methods
                enhanced_prevention = self._parse_suggestions(generated_text)
                
                # Combine base and enhanced prevention methods
                combined_prevention = self._combine_suggestions(
                    base_prevention.get(disease_class, []), 
                    enhanced_prevention
                )
                
                return combined_prevention
                
            except (Exception, KeyboardInterrupt) as e:
                print(f"LLM enhancement failed: {e}. Using base prevention methods.")
                return base_prevention.get(disease_class, [])
        else:
            # Return base prevention methods if LLM not available or no image
            return base_prevention.get(disease_class, [])
    
    def _parse_suggestions(self, text):
        """
        Parse LLM-generated text into a list of suggestions
        
        Args:
            text (str): LLM-generated text
            
        Returns:
            list: Parsed suggestions
        """
        # Simple parsing - split by numbered items or bullet points
        suggestions = []
        
        # Split by common delimiters
        lines = text.split('\n')
        for line in lines:
            line = line.strip()
            # Check if line starts with a number or bullet point
            if line and (line[0].isdigit() or line.startswith('-') or line.startswith('*') or line.startswith('•')):
                # Remove numbering/bullets and clean
                cleaned = line
                if line[0].isdigit():
                    # Remove leading number and period
                    parts = line.split('.', 1)
                    if len(parts) > 1:
                        cleaned = parts[1].strip()
                elif line.startswith('-') or line.startswith('*') or line.startswith('•'):
                    # Remove bullet
                    cleaned = line[1:].strip()
                
                if cleaned:
                    suggestions.append(cleaned)
        
        # If no structured suggestions found, split by sentences
        if not suggestions:
            sentences = text.split('. ')
            suggestions = [s.strip() + '.' for s in sentences if len(s.strip()) > 10]
        
        return suggestions[:10]  # Limit to 10 suggestions
    
    def _combine_suggestions(self, base_suggestions, enhanced_suggestions):
        """
        Combine base and enhanced suggestions, removing duplicates
        
        Args:
            base_suggestions (list): Base suggestions
            enhanced_suggestions (list): Enhanced suggestions from LLM
            
        Returns:
            list: Combined unique suggestions
        """
        # Start with base suggestions
        combined = list(base_suggestions)
        
        # Add enhanced suggestions that are not already in base
        for suggestion in enhanced_suggestions:
            # Simple duplicate check
            is_duplicate = False
            for base in combined:
                # Check if enhanced suggestion is similar to base
                if suggestion.lower() in base.lower() or base.lower() in suggestion.lower():
                    is_duplicate = True
                    break
            
            if not is_duplicate and suggestion not in combined:
                combined.append(suggestion)
        
        # Limit to 10 suggestions
        return combined[:10]
    
    def get_enhanced_analysis(self, disease_class, confidence, image_path=None):
        """
        Get enhanced analysis including recovery suggestions and prevention methods
        
        Args:
            disease_class (str): The identified disease class
            confidence (float): Confidence level of the prediction
            image_path (str, optional): Path to the image for analysis
            
        Returns:
            dict: Enhanced analysis with recovery and prevention information
        """
        recovery_suggestions = self.generate_recovery_suggestions(disease_class, confidence, image_path)
        prevention_methods = self.generate_prevention_methods(disease_class, confidence, image_path)
        
        return {
            "recovery_suggestions": recovery_suggestions,
            "prevention_methods": prevention_methods
        }

# For testing purposes
if __name__ == "__main__":
    # This would be used for testing
    pass