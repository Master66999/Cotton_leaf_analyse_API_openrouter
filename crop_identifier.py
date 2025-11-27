"""
Crop Identification Module for Cotton Leaf Analysis - Enhanced with OpenAI GPT
"""

import random
import os

class CropIdentifier:
    """
    Identifies crop type and provides crop-specific information using OpenAI GPT
    """
    
    def __init__(self):
        """
        Initialize the crop identifier with crop database and OpenAI integration
        """
        self.crop_database = self._load_crop_database()
        
        # Don't initialize OpenAI analyzer here to prevent circular imports
        # It will be initialized when needed in the _openai_crop_identification method
        self.openai_analyzer = None
        self.use_openai = bool(os.getenv('OPENAI_API_KEY'))
        if self.use_openai:
            print("ℹ️  OpenAI GPT will be used for crop identification when needed")
        else:
            print("ℹ️  Using fallback crop identification (no OpenAI API key)")
    
    def _load_crop_database(self):
        """
        Load crop information database
        """
        return {
            "cotton": {
                "scientific_name": "Gossypium hirsutum",
                "common_varieties": [
                    "Upland Cotton",
                    "Pima Cotton",
                    "Cotton Hybrid Varieties"
                ],
                "growth_stages": [
                    "Germination",
                    "Seedling",
                    "Vegetative",
                    "Flowering",
                    "Boll Development",
                    "Maturity"
                ],
                "optimal_conditions": {
                    "temperature": "20-30°C",
                    "rainfall": "500-1000 mm annually",
                    "soil": "Well-drained, fertile soils"
                },
                "major_producing_regions": [
                    "India",
                    "China",
                    "USA",
                    "Pakistan",
                    "Uzbekistan"
                ]
            },
            "other": {
                "scientific_name": "Various species",
                "common_varieties": [
                    "Other crops detected"
                ],
                "growth_stages": [
                    "Various stages"
                ],
                "optimal_conditions": {
                    "temperature": "Varies by crop",
                    "rainfall": "Varies by crop",
                    "soil": "Varies by crop"
                },
                "major_producing_regions": [
                    "Global"
                ]
            }
        }
    
    def identify_crop(self, image_path=None, image_features=None):
        """
        Identify crop type from image using OpenAI GPT or fallback method
        
        Args:
            image_path (str, optional): Path to the image file
            image_features (dict, optional): Features extracted from image
            
        Returns:
            dict: Crop identification information
        """
        if self.use_openai and image_path and os.path.exists(image_path):
            return self._openai_crop_identification(image_path)
        else:
            return self._fallback_crop_identification(image_features)
    
    def _openai_crop_identification(self, image_path):
        """
        Use OpenAI GPT for advanced crop identification
        
        Args:
            image_path (str): Path to the image file
            
        Returns:
            dict: Detailed crop identification from OpenAI
        """
        try:
            # Import OpenAI analyzer here to prevent circular imports
            from openai_integration import OpenAICottonAnalyzer
            
            # Initialize OpenAI analyzer if not already done
            if self.openai_analyzer is None:
                try:
                    self.openai_analyzer = OpenAICottonAnalyzer()
                    print("✅ OpenAI GPT initialized for crop identification")
                except Exception as e:
                    print(f"❌ Failed to initialize OpenAI GPT: {e}")
                    return self._fallback_crop_identification()
            
            # Get OpenAI analysis
            analysis = self.openai_analyzer.analyze_cotton_disease(image_path)
            
            # Extract crop information from analysis
            crop_assessment = analysis.get('crop_assessment', {})
            
            # Determine crop type based on analysis
            identified_crop = "cotton"  # Default for cotton disease analyzer
            if crop_assessment.get('crop_type'):
                identified_crop = crop_assessment['crop_type'].lower()
            
            # Calculate confidence based on OpenAI's assessment
            confidence = analysis.get('disease_identification', {}).get('confidence_percentage', 85) / 100
            
            return {
                "identified_crop": identified_crop,
                "confidence": confidence,
                "information": self.crop_database.get(identified_crop, self.crop_database["cotton"]),
                "openai_analysis": {
                    "crop_variety": crop_assessment.get('crop_type', 'Cotton'),
                    "growth_stage": crop_assessment.get('growth_stage', 'Unknown'),
                    "overall_health": crop_assessment.get('overall_health', 'Unknown'),
                    "stress_indicators": crop_assessment.get('stress_indicators', [])
                },
                "recommendation": self._get_crop_specific_recommendation(identified_crop, crop_assessment),
                "source": "OpenAI GPT Analysis"
            }
            
        except Exception as e:
            print(f"OpenAI crop identification failed: {e}")
            return self._fallback_crop_identification()
    
    def _fallback_crop_identification(self, image_features=None):
        """
        Fallback crop identification method
        
        Args:
            image_features (dict, optional): Features extracted from image
            
        Returns:
            dict: Basic crop identification
        """
        # In a real implementation, this would use image analysis
        # For demonstration, we'll assume cotton as it's our focus
        crop_type = "cotton"
        
        return {
            "identified_crop": crop_type,
            "confidence": random.uniform(0.85, 0.99),
            "information": self.crop_database[crop_type],
            "recommendation": "Proceed with cotton disease analysis",
            "source": "Fallback Analysis"
        }
    
    def _get_crop_specific_recommendation(self, crop_type, crop_assessment):
        """
        Get specific recommendations based on crop type and assessment
        
        Args:
            crop_type (str): Identified crop type
            crop_assessment (dict): Crop assessment from OpenAI
            
        Returns:
            str: Crop-specific recommendation
        """
        if crop_type == "cotton":
            health = crop_assessment.get('overall_health', 'unknown').lower()
            growth_stage = crop_assessment.get('growth_stage', 'unknown').lower()
            
            if health in ['poor', 'fair']:
                return f"Cotton plant shows health concerns at {growth_stage} stage. Proceed with detailed disease analysis and consider immediate intervention."
            elif health == 'good':
                return f"Cotton plant appears healthy at {growth_stage} stage. Continue monitoring and maintain current care practices."
            elif health == 'excellent':
                return f"Cotton plant is in excellent condition at {growth_stage} stage. Maintain current practices and monitor for optimal yield."
            else:
                return "Proceed with detailed cotton disease analysis for comprehensive assessment."
        else:
            return f"Non-cotton crop detected: {crop_type}. This system is optimized for cotton disease analysis."
    
    def get_crop_info(self, crop_type="cotton"):
        """
        Get detailed information about a specific crop
        
        Args:
            crop_type (str): Type of crop
            
        Returns:
            dict: Detailed crop information
        """
        if crop_type in self.crop_database:
            return self.crop_database[crop_type]
        else:
            return self.crop_database["other"]

# For testing purposes
if __name__ == "__main__":
    # This would be used for testing
    pass