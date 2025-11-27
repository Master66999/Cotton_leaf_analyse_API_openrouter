"""
Fertilizer Recommendation System for Cotton Crops - Enhanced with OpenAI GPT
"""

import os

class FertilizerRecommender:
    """
    Recommends fertilizers based on disease type and crop conditions using OpenAI GPT
    """
    
    def __init__(self):
        """
        Initialize the fertilizer recommendation system with OpenAI integration
        """
        self.fertilizer_database = self._load_fertilizer_database()
        
        # Don't initialize OpenAI analyzer here to prevent circular imports
        # It will be initialized when needed in the _openai_fertilizer_recommendation method
        self.openai_analyzer = None
        self.use_openai = bool(os.getenv('OPENAI_API_KEY'))
        if self.use_openai:
            print("ℹ️  OpenAI GPT will be used for fertilizer recommendations when needed")
        else:
            print("ℹ️  Using fallback fertilizer recommendations (no OpenAI API key)")
    
    def _load_fertilizer_database(self):
        """
        Load fertilizer recommendations for different diseases and conditions
        """
        return {
            "bacterial_blight": {
                "name": "Bacterial Blight Treatment",
                "primary": "Copper-based fungicides (0.5% copper sulfate)",
                "secondary": "Potassium nitrate (to boost plant immunity)",
                "application": "Foliar spray every 10-14 days during outbreak",
                "quantity": "2-3 kg per hectare",
                "timing": "Early morning or late evening",
                "precautions": "Avoid application during flowering stage"
            },
            "curl_virus": {
                "name": "Curl Virus Management",
                "primary": "Neem cake (500 kg per hectare) + Trichoderma",
                "secondary": "Zinc sulfate (2% solution)",
                "application": "Soil application + Foliar spray",
                "quantity": "Soil: 5 kg per hectare, Foliar: 2 kg per hectare",
                "timing": "Pre-planting and during early growth stages",
                "precautions": "Combine with whitefly control measures"
            },
            "fussarium_wilt": {
                "name": "Fusarium Wilt Treatment",
                "primary": "Trichoderma harzianum (1 kg per hectare)",
                "secondary": "Calcium nitrate (to improve soil health)",
                "application": "Seed treatment + Soil drenching",
                "quantity": "Seed: 10 g per kg seed, Soil: 5 kg per hectare",
                "timing": "At seed treatment and after transplanting",
                "precautions": "Ensure good soil drainage"
            },
            "healthy": {
                "name": "General Crop Nutrition",
                "primary": "NPK (17:17:17) balanced fertilizer",
                "secondary": "Micronutrients (Zn, Fe, Mn, B)",
                "application": "Basal application + Top dressing",
                "quantity": "Basal: 100 kg per hectare, Top dressing: 50 kg per hectare",
                "timing": "At planting and 30-45 days after planting",
                "precautions": "Apply based on soil test results"
            }
        }
    
    def get_recommendation(self, disease_class, disease_analysis=None, soil_conditions=None, image_path=None):
        """
        Get fertilizer recommendation for a specific disease using OpenAI GPT or fallback
        
        Args:
            disease_class (str): Disease class name
            disease_analysis (dict, optional): Full disease analysis from OpenAI
            soil_conditions (dict, optional): Soil condition information
            image_path (str, optional): Path to the analyzed image
            
        Returns:
            dict: Enhanced fertilizer recommendation
        """
        if self.use_openai and disease_analysis:
            return self._openai_fertilizer_recommendation(
                disease_class, disease_analysis, soil_conditions
            )
        else:
            return self._fallback_recommendation(disease_class)
    
    def _openai_fertilizer_recommendation(self, disease_class, disease_analysis, soil_conditions=None):
        """
        Get advanced fertilizer recommendations using OpenAI GPT
        
        Args:
            disease_class (str): Disease class name
            disease_analysis (dict): Complete disease analysis
            soil_conditions (dict, optional): Soil information
            
        Returns:
            dict: Comprehensive fertilizer recommendation from OpenAI
        """
        try:
            # Import OpenAI analyzer here to prevent circular imports
            from openai_integration import OpenAICottonAnalyzer
            
            # Initialize OpenAI analyzer if not already done
            if self.openai_analyzer is None:
                try:
                    self.openai_analyzer = OpenAICottonAnalyzer()
                    print("✅ OpenAI GPT initialized for fertilizer recommendations")
                except Exception as e:
                    print(f"❌ Failed to initialize OpenAI GPT: {e}")
                    return self._fallback_recommendation(disease_class)
            
            # Get OpenAI-powered fertilizer recommendations
            openai_recommendations = self.openai_analyzer.get_fertilizer_recommendations(
                disease_analysis, soil_conditions
            )
            
            # Combine with fallback recommendations for safety
            fallback_rec = self._fallback_recommendation(disease_class)
            
            # Create enhanced recommendation structure
            enhanced_recommendation = {
                "name": f"AI-Enhanced {disease_class.replace('_', ' ').title()} Treatment",
                "openai_analysis": openai_recommendations,
                "fallback_safety": fallback_rec,
                "source": "OpenAI GPT + Database",
                "confidence": "High (AI-Powered)"
            }
            
            # Extract key information from OpenAI response
            if "immediate_treatment" in openai_recommendations:
                immediate = openai_recommendations["immediate_treatment"]
                enhanced_recommendation.update({
                    "primary": immediate.get("primary_fertilizer", fallback_rec["primary"]),
                    "application": immediate.get("application_method", fallback_rec["application"]),
                    "quantity": immediate.get("application_rate", fallback_rec["quantity"]),
                    "timing": immediate.get("timing", fallback_rec["timing"]),
                    "frequency": immediate.get("frequency", "As recommended")
                })
            
            if "nutritional_correction" in openai_recommendations:
                nutrition = openai_recommendations["nutritional_correction"]
                enhanced_recommendation["nutritional_analysis"] = nutrition
            
            if "application_schedule" in openai_recommendations:
                enhanced_recommendation["detailed_schedule"] = openai_recommendations["application_schedule"]
            
            if "cost_estimate" in openai_recommendations:
                enhanced_recommendation["cost_analysis"] = openai_recommendations["cost_estimate"]
            
            if "precautions" in openai_recommendations:
                enhanced_recommendation["precautions"] = openai_recommendations["precautions"]
            
            return enhanced_recommendation
            
        except Exception as e:
            print(f"OpenAI fertilizer recommendation failed: {e}")
            # Return fallback with error information
            fallback = self._fallback_recommendation(disease_class)
            fallback["openai_error"] = str(e)
            fallback["source"] = "Fallback (OpenAI failed)"
            return fallback
    
    def _fallback_recommendation(self, disease_class):
        """
        Fallback fertilizer recommendation method
        
        Args:
            disease_class (str): Disease class name
            
        Returns:
            dict: Basic fertilizer recommendation
        """
        if disease_class in self.fertilizer_database:
            recommendation = self.fertilizer_database[disease_class].copy()
            recommendation["source"] = "Database Lookup"
            return recommendation
        else:
            # Return healthy plant recommendation as default
            recommendation = self.fertilizer_database["healthy"].copy()
            recommendation["source"] = "Default Recommendation"
            return recommendation
    
    def get_crop_nutrition_guide(self, growth_stage=None, soil_analysis=None):
        """
        Get enhanced crop nutrition guide using OpenAI GPT if available
        
        Args:
            growth_stage (str, optional): Current growth stage
            soil_analysis (dict, optional): Soil analysis results
            
        Returns:
            dict: Enhanced crop nutrition information
        """
        base_guide = {
            "growth_stages": {
                "germination": {
                    "nutrients": "Phosphorus for root development",
                    "recommendation": "Apply diammonium phosphate (DAP) at planting"
                },
                "vegetative": {
                    "nutrients": "Nitrogen for leaf growth",
                    "recommendation": "Apply urea 20-30 days after planting"
                },
                "flowering": {
                    "nutrients": "Potassium for boll development",
                    "recommendation": "Apply muriate of potash during flowering"
                },
                "boll_development": {
                    "nutrients": "Balanced nutrition with micronutrients",
                    "recommendation": "Foliar spray with micronutrient complex"
                }
            },
            "soil_health": {
                "ph_level": "6.0-7.5 is optimal for cotton",
                "organic_matter": "2-3% organic matter recommended",
                "drainage": "Well-drained soils preferred"
            }
        }
        
        if self.use_openai and (growth_stage or soil_analysis):
            try:
                # Create enhanced nutrition guide using OpenAI
                enhanced_guide = self._get_openai_nutrition_guide(growth_stage, soil_analysis, base_guide)
                return enhanced_guide
            except Exception as e:
                print(f"OpenAI nutrition guide failed: {e}")
                base_guide["openai_error"] = str(e)
        
        base_guide["source"] = "Standard Guidelines"
        return base_guide
    
    def _get_openai_nutrition_guide(self, growth_stage, soil_analysis, base_guide):
        """
        Get enhanced nutrition guide using OpenAI GPT
        
        Args:
            growth_stage (str): Current growth stage
            soil_analysis (dict): Soil analysis results
            base_guide (dict): Base nutrition guide
            
        Returns:
            dict: Enhanced nutrition guide
        """
        try:
            import json
            
            # Create prompt for OpenAI
            prompt = f"""
            As an expert agricultural nutritionist for cotton crops, enhance the following nutrition guide:
            
            CURRENT GROWTH STAGE: {growth_stage or 'Not specified'}
            SOIL ANALYSIS: {json.dumps(soil_analysis or {}, indent=2)}
            BASE GUIDE: {json.dumps(base_guide, indent=2)}
            
            Provide an enhanced nutrition guide in JSON format:
            {{
                "stage_specific_recommendations": {{
                    "current_stage": "specific recommendations for current growth stage",
                    "nutrient_priorities": ["prioritized nutrients for this stage"],
                    "application_timing": "optimal timing for current stage"
                }},
                "soil_based_adjustments": {{
                    "ph_corrections": "adjustments based on soil pH",
                    "nutrient_deficiencies": ["likely deficiencies to address"],
                    "organic_matter_recommendations": "organic amendments needed"
                }},
                "enhanced_schedule": {{
                    "weekly_plan": "week by week nutrition plan",
                    "monitoring_points": ["what to monitor"],
                    "adjustment_triggers": ["when to modify the plan"]
                }},
                "economic_optimization": {{
                    "cost_effective_options": ["budget-friendly alternatives"],
                    "roi_maximizing_nutrients": ["nutrients with best return on investment"]
                }}
            }}
            
            Focus on practical, implementable recommendations.
            """
            
            response = self.openai_analyzer.model.generate_content(prompt)
            
            try:
                enhanced_data = json.loads(response.text)
                
                # Combine with base guide
                enhanced_guide = base_guide.copy()
                enhanced_guide["openai_enhanced"] = enhanced_data
                enhanced_guide["source"] = "OpenAI GPT Enhanced"
                
                return enhanced_guide
                
            except json.JSONDecodeError:
                # If JSON parsing fails, add raw response
                enhanced_guide = base_guide.copy()
                enhanced_guide["openai_raw_response"] = response.text
                enhanced_guide["source"] = "OpenAI GPT (Raw)"
                return enhanced_guide
                
        except Exception as e:
            raise Exception(f"OpenAI nutrition guide generation failed: {str(e)}")

# For testing purposes
if __name__ == "__main__":
    # This would be used for testing
    pass