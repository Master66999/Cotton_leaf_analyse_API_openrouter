"""
Google Gemini API Integration for Cotton Disease Analysis
This module integrates Google Gemini API for advanced image analysis,
crop identification, fertilizer recommendations, and prevention strategies.
"""

import google.generativeai as genai
import base64
import os
import json
from typing import Dict, List, Optional, Tuple
from PIL import Image
import io

# Try to load environment variables from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv is optional

class GeminiCottonAnalyzer:
    """
    Gemini-powered cotton disease analyzer that provides comprehensive analysis
    including disease identification, fertilizer recommendations, and prevention strategies.
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Gemini analyzer
        
        Args:
            api_key (str, optional): Gemini API key. If None, will look for GEMINI_API_KEY env variable
        """
        # Set up API key with new provided key
        self.api_key = api_key or os.getenv('GEMINI_API_KEY') or "AIzaSyCY2qKdVDRH-9OdN_48BYFiNJgvHDaUblg"
        if not self.api_key:
            raise ValueError("Gemini API key is required. Set GEMINI_API_KEY environment variable or pass api_key parameter.")
        
        try:
            # Configure Gemini
            genai.configure(api_key=self.api_key)
            print("✅ Gemini API configured successfully")
            
            # Get the model name from environment variables or use a default
            model_name = os.getenv('GEMINI_MODEL', 'gemini-2.5-flash')
            print(f"🔍 Using model from environment: {model_name}")
            
            # Define very relaxed safety settings
            safety_settings = [
                {
                    "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                    "threshold": "BLOCK_NONE"
                },
                {
                    "category": "HARM_CATEGORY_HARASSMENT",
                    "threshold": "BLOCK_NONE"
                },
                {
                    "category": "HARM_CATEGORY_HATE_SPEECH",
                    "threshold": "BLOCK_NONE"
                },
                {
                    "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                    "threshold": "BLOCK_NONE"
                }
            ]
            
            # Try to initialize the specified model with relaxed safety settings
            try:
                self.model = genai.GenerativeModel(model_name, safety_settings=safety_settings)
                # Test the model with a simple prompt
                test_response = self.model.generate_content("Hello, are you working?", generation_config={"max_output_tokens": 10})
                
                # Check if we got a valid response
                if test_response and hasattr(test_response, 'candidates') and len(test_response.candidates) > 0:
                    candidate = test_response.candidates[0]
                    # Check if the response was blocked by safety filters
                    if hasattr(candidate, 'finish_reason') and candidate.finish_reason == 2:  # FinishReason.SAFETY
                        print(f"⚠️  Model {model_name} blocked by safety filters, but we'll still use it")
                        # Even if blocked, we'll still set the model as available since we have relaxed settings
                        self.model_name = model_name
                    elif hasattr(test_response, 'text') and test_response.text:
                        print(f"✅ Successfully initialized model: {model_name}")
                        self.model_name = model_name
                    else:
                        print(f"⚠️  Model {model_name} test returned no valid response, trying fallback models")
                        self.model = None
                        self.model_name = "unavailable"
                elif test_response and hasattr(test_response, 'text') and test_response.text:
                    # Direct text access (newer API versions)
                    print(f"✅ Successfully initialized model: {model_name}")
                    self.model_name = model_name
                else:
                    print(f"⚠️  Model {model_name} test returned no valid response, trying fallback models")
                    self.model = None
                    self.model_name = "unavailable"
                    
            except Exception as e:
                print(f"⚠️  Model {model_name} not available: {str(e)}")
                self.model = None
                self.model_name = "unavailable"
            
            # If the specified model didn't work, try fallback models
            if not self.model:
                print("🔍 Trying fallback models...")
                fallback_models = [
                    'gemini-2.5-flash',
                    'gemini-2.0-flash',
                    'gemini-flash-latest',
                    'gemini-pro-latest',
                    'gemini-1.5-pro-latest'
                ]
                
                model_set = False
                for fallback_model in fallback_models:
                    try:
                        print(f"🔍 Testing fallback model: {fallback_model}")
                        self.model = genai.GenerativeModel(fallback_model, safety_settings=safety_settings)
                        # Test the model with a simple prompt
                        test_response = self.model.generate_content("Hello, are you working?", generation_config={"max_output_tokens": 10})
                        
                        # Check if we got a valid response
                        if test_response and hasattr(test_response, 'candidates') and len(test_response.candidates) > 0:
                            candidate = test_response.candidates[0]
                            # Check if the response was blocked by safety filters
                            if hasattr(candidate, 'finish_reason') and candidate.finish_reason == 2:  # FinishReason.SAFETY
                                print(f"⚠️  Fallback model {fallback_model} blocked by safety filters, but we'll still use it")
                                self.model_name = fallback_model
                                model_set = True
                                break
                            elif hasattr(test_response, 'text') and test_response.text:
                                print(f"✅ Successfully initialized fallback model: {fallback_model}")
                                self.model_name = fallback_model
                                model_set = True
                                break
                            else:
                                print(f"⚠️  Fallback model {fallback_model} test returned no valid response")
                                continue
                        elif test_response and hasattr(test_response, 'text') and test_response.text:
                            # Direct text access (newer API versions)
                            print(f"✅ Successfully initialized fallback model: {fallback_model}")
                            self.model_name = fallback_model
                            model_set = True
                            break
                        else:
                            print(f"⚠️  Fallback model {fallback_model} test returned no valid response")
                            continue
                            
                    except Exception as e:
                        print(f"⚠️  Fallback model {fallback_model} not available: {str(e)}")
                        continue
                
                if not model_set:
                    # If all models fail, set model to None
                    self.model = None
                    self.model_name = "unavailable"
                    print("❌ No working models found. Gemini analysis will not be available.")
                else:
                    print(f"✅ Using model: {self.model_name}")
                
        except Exception as e:
            print(f"❌ Error initializing Gemini: {str(e)}")
            # Even if initialization fails, we'll handle it gracefully in the analysis methods
            self.model = None
            self.model_name = "unavailable"
    
    def _load_cotton_knowledge(self) -> Dict:
        """Load comprehensive cotton disease knowledge base"""
        return {
            "diseases": {
                "bacterial_blight": {
                    "scientific_name": "Xanthomonas citri pv. malvacearum",
                    "symptoms": ["water-soaked lesions", "angular spots", "yellow halos", "leaf drop"],
                    "favorable_conditions": ["high humidity", "warm temperatures", "overhead irrigation"]
                },
                "curl_virus": {
                    "scientific_name": "Cotton leaf curl virus (CLCuV)",
                    "symptoms": ["upward leaf curling", "thickening", "stunted growth", "reduced bolls"],
                    "vector": "whitefly (Bemisia tabaci)"
                },
                "fusarium_wilt": {
                    "scientific_name": "Fusarium oxysporum f. sp. vasinfectum",
                    "symptoms": ["yellowing", "wilting", "vascular discoloration", "stunted growth"],
                    "soil_borne": True
                }
            },
            "growth_stages": ["germination", "seedling", "vegetative", "flowering", "boll_development", "maturity"],
            "optimal_conditions": {
                "temperature": "20-30°C",
                "rainfall": "500-1000mm annually",
                "soil_ph": "6.0-7.5"
            }
        }
    
    def _prepare_image_for_gemini(self, image_path: str) -> Tuple[str, str]:
        """
        Prepare image for Gemini API
        
        Args:
            image_path (str): Path to the image file
            
        Returns:
            Tuple[str, str]: Base64 encoded image and mime type
        """
        try:
            # Open and process image
            with Image.open(image_path) as img:
                # Convert to RGB if necessary
                if img.mode != 'RGB':
                    img = img.convert('RGB')
                
                # Resize if too large (Gemini has size limits)
                max_size = 1024
                if max(img.size) > max_size:
                    img.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
                
                # Convert to bytes
                img_byte_arr = io.BytesIO()
                img.save(img_byte_arr, format='JPEG', quality=85)
                img_byte_arr = img_byte_arr.getvalue()
                
                # Encode to base64
                img_base64 = base64.b64encode(img_byte_arr).decode('utf-8')
                
                return img_base64, "image/jpeg"
                
        except Exception as e:
            raise Exception(f"Error preparing image for Gemini: {str(e)}")
    
    def analyze_cotton_disease(self, image_path: str) -> Dict:
        """
        Comprehensive cotton disease analysis using Gemini with advanced training
        
        Args:
            image_path (str): Path to the cotton leaf image
            
        Returns:
            Dict: Comprehensive analysis results with detailed descriptions and prevention
        """
        # Check if model is available
        if not self.model:
            return {
                "error": "Gemini model not available",
                "disease_identification": {
                    "primary_disease": "error",
                    "confidence_percentage": 0,
                    "reasoning": "AI analysis service is not available"
                }
            }
        
        try:
            # Prepare image
            img_base64, mime_type = self._prepare_image_for_gemini(image_path)
            
            # Create advanced prompt with domain expertise and few-shot learning
            prompt = f"""
            You are Dr. AgriBot, a world-renowned agricultural pathologist specializing in cotton diseases with 25+ years of experience. 
            You have published 150+ research papers on cotton pathology and have worked extensively in field diagnostics across 
            different cotton-growing regions globally.

            EXPERTISE CONTEXT:
            - Advanced cotton disease identification and pathology
            - Integrated pest and disease management strategies
            - Precision agriculture and digital diagnostics
            - Climate-adaptive agricultural practices
            - Sustainable cotton production systems

            COTTON DISEASE KNOWLEDGE BASE:
            {json.dumps(self.cotton_knowledge, indent=2)}

            FEW-SHOT EXAMPLES:
            EXAMPLE 1:
            INPUT: Cotton leaf with water-soaked lesions and yellow halos
            EXPERT ANALYSIS:
            CLASS: bacterial_blight
            DESCRIPTION: Bacterial blight caused by Xanthomonas citri pv. malvacearum. The water-soaked lesions with yellow halos are characteristic symptoms of this bacterial pathogen.
            SYMPTOMS: Water-soaked spots, angular lesions, yellow halos, potential leaf drop
            RECOVERY: Remove infected plant parts, apply copper-based bactericides, improve air circulation, avoid overhead irrigation
            PREVENTION: Use disease-free seeds, crop rotation, field sanitation, preventive copper applications

            EXAMPLE 2:
            INPUT: Cotton leaf showing upward curling with thickened appearance
            EXPERT ANALYSIS:
            CLASS: curl_virus
            DESCRIPTION: Cotton leaf curl virus transmitted by whiteflies. Causes characteristic upward leaf curling and thickening.
            SYMPTOMS: Upward leaf curling, leaf thickening, crinkled appearance, stunted growth
            RECOVERY: Control whitefly populations, remove infected plants, use reflective mulches
            PREVENTION: Plant resistant varieties, control whitefly vectors, maintain field hygiene

            TASK: Analyze the provided cotton leaf image with the precision of an expert pathologist. Consider disease progression stages, environmental factors, differential diagnosis, and regional disease patterns.

            Provide your analysis in this exact JSON format:

            {{
                "disease_identification": {{
                    "primary_disease": "disease_name or healthy",
                    "scientific_name": "scientific name of pathogen if applicable",
                    "confidence_percentage": 0-100,
                    "secondary_possibilities": ["other possible diseases with confidence scores"],
                    "reasoning": "detailed explanation of visual indicators and diagnostic features"
                }},
                "detailed_description": {{
                    "disease_overview": "comprehensive description of the disease",
                    "causal_agent": "pathogen details including life cycle",
                    "transmission_method": "how the disease spreads",
                    "host_range": "other plants that can be affected"
                }},
                "visual_symptoms": {{
                    "observed_symptoms": ["detailed list of visible symptoms"],
                    "affected_areas": ["specific parts of leaf/plant affected"],
                    "severity_level": "mild/moderate/severe with percentage",
                    "disease_progression": "early/intermediate/advanced with timeline",
                    "differential_diagnosis": "how to distinguish from similar diseases"
                }},
                "crop_assessment": {{
                    "crop_type": "cotton variety if identifiable",
                    "growth_stage": "estimated growth stage with details",
                    "overall_health": "poor/fair/good/excellent with reasoning",
                    "stress_indicators": ["any stress signs visible"],
                    "yield_impact": "estimated impact on cotton yield"
                }},
                "environmental_factors": {{
                    "likely_conditions": ["environmental conditions that contributed"],
                    "risk_factors": ["environmental risks identified"],
                    "seasonal_influence": "how season affects disease development",
                    "climate_adaptation": "how climate change might affect this disease"
                }},
                "immediate_treatment": {{
                    "urgent_actions": ["immediate steps to take within 24-48 hours"],
                    "chemical_treatments": ["specific fungicides/bactericides with application rates"],
                    "cultural_practices": ["immediate cultural control measures"],
                    "quarantine_measures": ["steps to prevent disease spread"]
                }},
                "prevention_strategies": {{
                    "cultural_control": ["long-term cultural practices"],
                    "biological_control": ["beneficial organisms and bio-pesticides"],
                    "chemical_prevention": ["preventive spray programs"],
                    "resistant_varieties": ["recommended resistant cotton varieties"],
                    "field_management": ["field preparation and maintenance practices"]
                }},
                "economic_impact": {{
                    "yield_loss_estimate": "percentage of yield loss if untreated",
                    "treatment_cost": "estimated cost of recommended treatments",
                    "prevention_cost": "cost of preventive measures",
                    "roi_analysis": "return on investment for treatment vs prevention"
                }},
                "monitoring_plan": {{
                    "inspection_schedule": "how often to check plants",
                    "early_warning_signs": ["symptoms to watch for"],
                    "record_keeping": ["data to track for future reference"],
                    "alert_thresholds": ["when to take action"]
                }}
            }}

            Analyze the image with the expertise of a seasoned pathologist and provide actionable, evidence-based recommendations.
            """
            
            # Send request to Gemini with enhanced configuration
            response = self.model.generate_content([
                prompt,
                {
                    "mime_type": mime_type,
                    "data": img_base64
                }
            ], generation_config={
                "temperature": 0.1,
                "top_p": 0.8,
                "top_k": 40,
                "max_output_tokens": 2048
            })
            
            # Parse response with better error handling
            try:
                analysis_result = json.loads(response.text)
                
                # Add additional metadata
                analysis_result["analysis_metadata"] = {
                    "timestamp": str(json.loads(json.dumps({}, default=str))),
                    "model_version": f"{getattr(self, 'model_name', 'gemini-1.5-flash')}-enhanced",
                    "expertise_level": "agricultural_pathologist",
                    "confidence_indicators": self._assess_response_quality(response.text)
                }
                
            except json.JSONDecodeError:
                # If JSON parsing fails, create structured response from text
                analysis_result = {
                    "disease_identification": {
                        "primary_disease": "analysis_error",
                        "confidence_percentage": 0,
                        "reasoning": response.text
                    },
                    "detailed_description": {
                        "disease_overview": "Unable to parse detailed analysis",
                        "raw_response": response.text
                    }
                }
            
            return analysis_result
            
        except Exception as e:
            error_msg = f"Gemini analysis failed: {str(e)}"
            print(f"❌ {error_msg}")
            return {
                "error": error_msg,
                "disease_identification": {
                    "primary_disease": "error",
                    "confidence_percentage": 0,
                    "reasoning": "Analysis could not be completed due to technical error"
                }
            }
    
    def _assess_response_quality(self, response_text: str) -> Dict:
        """Assess the quality of Gemini response"""
        quality_indicators = {
            "has_detailed_description": any(term in response_text.lower() for term in ["description", "pathogen", "causal"]),
            "has_treatment_recommendations": any(term in response_text.lower() for term in ["treatment", "fungicide", "bactericide"]),
            "has_prevention_strategies": any(term in response_text.lower() for term in ["prevention", "control", "management"]),
            "has_economic_analysis": any(term in response_text.lower() for term in ["cost", "yield", "economic", "roi"]),
            "response_length": len(response_text.split()),
            "technical_accuracy": any(term in response_text.lower() for term in ["xanthomonas", "fusarium", "virus", "pathogen"])
        }
        
        quality_score = sum(quality_indicators.values()) / len(quality_indicators)
        
        return {
            "quality_score": quality_score,
            "indicators": quality_indicators,
            "assessment": "excellent" if quality_score > 0.8 else "good" if quality_score > 0.6 else "needs_improvement"
        }
    
    def get_fertilizer_recommendations(self, disease_info: Dict, soil_conditions: Dict = None) -> Dict:
        """
        Get comprehensive Gemini-powered fertilizer recommendations with detailed analysis
        
        Args:
            disease_info (Dict): Disease identification results
            soil_conditions (Dict, optional): Soil condition information
            
        Returns:
            Dict: Comprehensive fertilizer recommendations
        """
        # Check if model is available
        if not self.model:
            return {
                "error": "Gemini model not available",
                "recommendation": "AI analysis service is not available"
            }
        
        try:
            # Prepare context
            disease_name = disease_info.get("disease_identification", {}).get("primary_disease", "unknown")
            confidence = disease_info.get("disease_identification", {}).get("confidence_percentage", 0)
            scientific_name = disease_info.get("disease_identification", {}).get("scientific_name", "unknown")
            
            prompt = f"""
            You are Dr. AgriBot, a world-renowned agricultural nutritionist and soil scientist specializing in cotton crop management with 25+ years of experience. 
            You have extensive expertise in:
            - Precision nutrient management for cotton crops
            - Disease-specific nutritional interventions
            - Soil health optimization
            - Sustainable fertilizer application strategies
            - Economic analysis of fertilizer programs

            DISEASE ANALYSIS CONTEXT:
            - Primary Disease: {disease_name}
            - Scientific Name: {scientific_name}
            - Confidence Level: {confidence}%
            - Detailed Analysis: {json.dumps(disease_info, indent=2)}

            SOIL CONDITIONS (if available):
            {json.dumps(soil_conditions or {}, indent=2)}

            Provide comprehensive fertilizer recommendations in this exact JSON format:

            {{
                "disease_specific_nutrition": {{
                    "pathogen_impact": "how the disease affects nutrient uptake and plant nutrition",
                    "nutrient_deficiencies": ["specific nutrients that become deficient due to this disease"],
                    "nutrient_antagonism": ["nutrients that may interfere with disease resistance"],
                    "recovery_nutrition": "nutritional strategy to help plant recover from disease"
                }},
                "immediate_treatment": {{
                    "primary_fertilizer": "specific fertilizer name, composition, and NPK ratio",
                    "application_rate": "precise amount per hectare/acre with calculation method",
                    "application_method": "detailed application technique (foliar, soil, fertigation)",
                    "timing": "exact timing considering disease stage and plant growth",
                    "frequency": "application schedule with intervals",
                    "mixing_instructions": "how to properly mix and prepare the fertilizer",
                    "equipment_needed": ["required application equipment"]
                }},
                "nutritional_correction": {{
                    "macro_nutrients": {{
                        "nitrogen": {{
                            "recommendation": "N requirements and timing",
                            "form": "preferred N form (urea, ammonium, nitrate)",
                            "application_rate": "kg N per hectare",
                            "timing": "when to apply N for disease recovery"
                        }},
                        "phosphorus": {{
                            "recommendation": "P requirements for root health and disease resistance",
                            "form": "preferred P form (DAP, MAP, rock phosphate)",
                            "application_rate": "kg P2O5 per hectare",
                            "timing": "when to apply P"
                        }},
                        "potassium": {{
                            "recommendation": "K requirements for plant strength and disease resistance",
                            "form": "preferred K form (KCl, K2SO4, KNO3)",
                            "application_rate": "kg K2O per hectare",
                            "timing": "when to apply K"
                        }}
                    }},
                    "micro_nutrients": {{
                        "essential": ["critical micronutrients for disease resistance"],
                        "deficiency_signs": ["visual signs of micronutrient deficiencies"],
                        "application_methods": ["how to apply micronutrients"],
                        "chelated_forms": ["recommended chelated micronutrient products"]
                    }},
                    "organic_amendments": {{
                        "compost": "compost recommendations for soil health",
                        "manure": "manure application guidelines",
                        "biofertilizers": ["recommended biofertilizer products"],
                        "green_manure": "cover crop recommendations"
                    }}
                }},
                "soil_health_optimization": {{
                    "ph_correction": {{
                        "current_ph": "assessed soil pH",
                        "target_ph": "optimal pH for cotton and disease resistance",
                        "correction_method": "how to adjust pH (lime, sulfur, etc.)",
                        "application_rate": "amount of amendment needed"
                    }},
                    "organic_matter": {{
                        "current_level": "assessed organic matter content",
                        "target_level": "optimal organic matter percentage",
                        "improvement_strategy": "how to increase organic matter",
                        "mulching": "mulching recommendations"
                    }},
                    "drainage_improvement": {{
                        "current_drainage": "drainage assessment",
                        "improvement_methods": ["drainage improvement techniques"],
                        "irrigation_management": "irrigation scheduling for disease prevention"
                    }}
                }},
                "application_schedule": {{
                    "immediate_actions": {{
                        "day_1": "urgent nutritional interventions",
                        "day_2_3": "follow-up applications",
                        "week_1": "first week treatment plan"
                    }},
                    "short_term": {{
                        "week_2_4": "monthly treatment plan",
                        "month_2_3": "extended treatment plan"
                    }},
                    "long_term": {{
                        "seasonal_plan": "full season nutritional strategy",
                        "annual_plan": "year-round soil health management"
                    }}
                }},
                "economic_analysis": {{
                    "fertilizer_costs": {{
                        "immediate_treatment": "cost of immediate fertilizer applications",
                        "seasonal_program": "cost of full season program",
                        "per_hectare": "total cost per hectare"
                    }},
                    "yield_impact": {{
                        "without_treatment": "expected yield loss without treatment",
                        "with_treatment": "expected yield with proper nutrition",
                        "net_benefit": "net economic benefit of treatment"
                    }},
                    "roi_calculation": {{
                        "investment": "total fertilizer investment",
                        "return": "expected yield value increase",
                        "roi_percentage": "return on investment percentage"
                    }}
                }},
                "monitoring_and_evaluation": {{
                    "soil_testing": {{
                        "frequency": "how often to test soil",
                        "parameters": ["what to test for"],
                        "interpretation": "how to interpret results"
                    }},
                    "plant_monitoring": {{
                        "visual_indicators": ["plant health indicators to watch"],
                        "tissue_testing": "when to do tissue analysis",
                        "growth_measurements": ["growth parameters to track"]
                    }},
                    "adjustment_criteria": {{
                        "when_to_adjust": "conditions requiring program adjustment",
                        "adjustment_methods": ["how to modify the program"]
                    }}
                }},
                "safety_and_precautions": {{
                    "handling_safety": ["fertilizer handling safety measures"],
                    "environmental_protection": ["environmental protection measures"],
                    "equipment_safety": ["equipment operation safety"],
                    "storage_requirements": ["fertilizer storage guidelines"]
                }}
            }}

            Provide scientifically accurate, economically viable, and practically implementable recommendations.
            """
            
            response = self.model.generate_content(prompt, generation_config={
                "temperature": 0.1,
                "top_p": 0.8,
                "top_k": 40,
                "max_output_tokens": 2048
            })
            
            try:
                fertilizer_recommendations = json.loads(response.text)
                
                # Add metadata
                fertilizer_recommendations["recommendation_metadata"] = {
                    "timestamp": str(json.loads(json.dumps({}, default=str))),
                    "expertise_level": "agricultural_nutritionist",
                    "disease_context": disease_name,
                    "model_version": getattr(self, 'model_name', 'unknown')
                }
                
                return fertilizer_recommendations
                
            except json.JSONDecodeError:
                return {
                    "error": "Failed to parse fertilizer recommendations",
                    "raw_response": response.text,
                    "recommendation_metadata": {
                        "timestamp": str(json.loads(json.dumps({}, default=str))),
                        "expertise_level": "agricultural_nutritionist",
                        "disease_context": disease_name,
                        "model_version": getattr(self, 'model_name', 'unknown')
                    }
                }
                
        except Exception as e:
            return {
                "error": f"Fertilizer recommendations failed: {str(e)}",
                "recommendation_metadata": {
                    "timestamp": str(json.loads(json.dumps({}, default=str))),
                    "expertise_level": "agricultural_nutritionist",
                    "disease_context": "unknown",
                    "model_version": getattr(self, 'model_name', 'unknown')
                }
            }
    
    def get_prevention_strategies(self, disease_info: Dict, regional_info: Dict = None) -> Dict:
        """
        Get comprehensive prevention strategies from Gemini with detailed analysis
        
        Args:
            disease_info (Dict): Disease identification results
            regional_info (Dict, optional): Regional farming information
            
        Returns:
            Dict: Comprehensive prevention strategies
        """
        try:
            disease_name = disease_info.get("disease_identification", {}).get("primary_disease", "unknown")
            scientific_name = disease_info.get("disease_identification", {}).get("scientific_name", "unknown")
            confidence = disease_info.get("disease_identification", {}).get("confidence_percentage", 0)
            
            prompt = f"""
            You are Dr. AgriBot, a world-renowned integrated pest management (IPM) specialist and agricultural extension expert specializing in cotton disease prevention with 25+ years of experience. 
            You have extensive expertise in:
            - Integrated disease management systems
            - Sustainable agricultural practices
            - Climate-adaptive farming strategies
            - Economic analysis of prevention programs
            - Regional agricultural extension work

            DISEASE ANALYSIS CONTEXT:
            - Primary Disease: {disease_name}
            - Scientific Name: {scientific_name}
            - Confidence Level: {confidence}%
            - Detailed Analysis: {json.dumps(disease_info, indent=2)}

            REGIONAL FARMING CONTEXT:
            {json.dumps(regional_info or {}, indent=2)}

            Provide comprehensive prevention strategies in this exact JSON format:

            {{
                "disease_epidemiology": {{
                    "pathogen_biology": "detailed understanding of the pathogen life cycle",
                    "transmission_vectors": ["how the disease spreads"],
                    "environmental_requirements": ["environmental conditions favoring disease"],
                    "host_susceptibility": "factors that make cotton susceptible",
                    "disease_cycle": "complete disease development cycle"
                }},
                "immediate_actions": {{
                    "quarantine_measures": {{
                        "isolation_protocol": "how to isolate affected plants",
                        "field_restrictions": "movement restrictions in the field",
                        "equipment_sanitization": "equipment cleaning procedures",
                        "personnel_protocols": "worker safety and hygiene measures"
                    }},
                    "sanitation": {{
                        "field_cleanup": "immediate field cleanup procedures",
                        "disinfection_methods": "disinfection techniques and products",
                        "waste_disposal": "proper disposal of infected plant material",
                        "equipment_cleaning": "equipment sanitization protocols"
                    }},
                    "plant_care": {{
                        "immediate_modifications": "immediate plant care changes",
                        "stress_reduction": "measures to reduce plant stress",
                        "nutritional_support": "nutritional support for plant health",
                        "environmental_control": "environmental modifications"
                    }}
                }},
                "cultural_practices": {{
                    "crop_rotation": {{
                        "recommended_rotation": "specific crop rotation schedule",
                        "alternative_crops": ["suitable rotation crops with benefits"],
                        "duration": "optimal rotation period",
                        "break_crop_benefits": "how break crops help prevent disease",
                        "rotation_planning": "long-term rotation planning strategy"
                    }},
                    "planting_practices": {{
                        "spacing": "optimal plant spacing for disease prevention",
                        "planting_depth": "recommended planting depth",
                        "timing": "best planting times to avoid disease",
                        "seed_treatment": "seed treatment recommendations",
                        "variety_selection": "disease-resistant variety selection"
                    }},
                    "irrigation_management": {{
                        "method": "recommended irrigation method",
                        "frequency": "optimal watering schedule",
                        "timing": "best times to water",
                        "water_quality": "water quality considerations",
                        "drainage": "drainage improvement strategies"
                    }},
                    "field_management": {{
                        "tillage_practices": "tillage methods for disease prevention",
                        "residue_management": "crop residue management",
                        "weed_control": "weed management for disease prevention",
                        "soil_health": "soil health improvement practices"
                    }}
                }},
                "biological_control": {{
                    "beneficial_organisms": {{
                        "microorganisms": ["beneficial bacteria and fungi"],
                        "insects": ["beneficial insects for pest control"],
                        "nematodes": ["beneficial nematodes"],
                        "application_methods": "how to introduce beneficial organisms"
                    }},
                    "bio_pesticides": {{
                        "products": ["recommended bio-pesticide products"],
                        "application_timing": "when to apply bio-pesticides",
                        "effectiveness": "expected effectiveness and limitations",
                        "integration": "how to integrate with other control methods"
                    }},
                    "companion_planting": {{
                        "beneficial_plants": ["companion plants that help prevent disease"],
                        "planting_arrangement": "how to arrange companion plants",
                        "benefits": "specific benefits of companion planting",
                        "maintenance": "care requirements for companion plants"
                    }}
                }},
                "chemical_prevention": {{
                    "preventive_sprays": {{
                        "fungicides": ["recommended fungicide products"],
                        "bactericides": ["recommended bactericide products"],
                        "application_rates": "proper application rates",
                        "mixing_instructions": "how to properly mix chemicals"
                    }},
                    "application_schedule": {{
                        "preventive_timing": "when to apply preventive treatments",
                        "seasonal_schedule": "seasonal application calendar",
                        "weather_considerations": "weather factors affecting application",
                        "crop_stage_timing": "application timing based on crop stage"
                    }},
                    "resistance_management": {{
                        "rotation_strategy": "chemical rotation strategy",
                        "resistance_prevention": "how to prevent resistance development",
                        "monitoring": "monitoring for resistance development",
                        "alternative_products": "alternative products when resistance occurs"
                    }}
                }},
                "monitoring_program": {{
                    "inspection_schedule": {{
                        "frequency": "how often to inspect plants",
                        "timing": "best times for inspection",
                        "weather_considerations": "weather factors affecting inspection",
                        "seasonal_variations": "seasonal inspection adjustments"
                    }},
                    "early_warning_signs": {{
                        "visual_symptoms": ["early visual symptoms to watch for"],
                        "environmental_indicators": ["environmental conditions to monitor"],
                        "plant_indicators": ["plant health indicators"],
                        "threshold_levels": "action thresholds for intervention"
                    }},
                    "record_keeping": {{
                        "data_to_track": ["important data to record"],
                        "record_format": "recommended record keeping format",
                        "analysis_methods": "how to analyze collected data",
                        "trend_identification": "how to identify disease trends"
                    }},
                    "technology_tools": {{
                        "monitoring_devices": ["useful monitoring devices"],
                        "mobile_apps": ["helpful mobile applications"],
                        "weather_stations": "weather monitoring recommendations",
                        "data_management": "data management and storage"
                    }}
                }},
                "seasonal_management": {{
                    "pre_season": {{
                        "field_preparation": "pre-season field preparation",
                        "equipment_maintenance": "equipment preparation and maintenance",
                        "supply_procurement": "supplies to procure before season",
                        "planning": "seasonal planning activities"
                    }},
                    "growing_season": {{
                        "active_monitoring": "during-season monitoring activities",
                        "preventive_applications": "preventive treatment applications",
                        "cultural_practices": "seasonal cultural practices",
                        "emergency_protocols": "emergency response procedures"
                    }},
                    "post_harvest": {{
                        "field_cleanup": "post-harvest field cleanup",
                        "equipment_storage": "equipment cleaning and storage",
                        "record_analysis": "analysis of season records",
                        "next_season_preparation": "preparation for next season"
                    }}
                }},
                "economic_considerations": {{
                    "cost_benefit_analysis": {{
                        "prevention_costs": "costs of prevention measures",
                        "disease_costs": "costs of disease if not prevented",
                        "net_benefit": "net economic benefit of prevention",
                        "break_even_analysis": "break-even point for prevention"
                    }},
                    "roi_estimate": {{
                        "investment": "total investment in prevention",
                        "return": "expected return from prevention",
                        "roi_percentage": "return on investment percentage",
                        "payback_period": "time to recover investment"
                    }},
                    "insurance_options": {{
                        "crop_insurance": "crop insurance considerations",
                        "disease_coverage": "disease-specific coverage options",
                        "premium_factors": "factors affecting insurance premiums",
                        "claim_process": "insurance claim process"
                    }},
                    "budget_planning": {{
                        "annual_budget": "annual prevention budget planning",
                        "cost_categories": "breakdown of cost categories",
                        "savings_opportunities": "opportunities to reduce costs",
                        "investment_priorities": "priority investments for prevention"
                    }}
                }},
                "regional_adaptations": {{
                    "climate_considerations": {{
                        "local_climate": "how local climate affects prevention",
                        "seasonal_variations": "seasonal climate variations",
                        "extreme_weather": "extreme weather event considerations",
                        "climate_change": "climate change adaptation strategies"
                    }},
                    "soil_conditions": {{
                        "soil_type": "how soil type affects prevention strategies",
                        "ph_considerations": "soil pH considerations",
                        "drainage": "drainage considerations",
                        "fertility": "soil fertility management"
                    }},
                    "local_practices": {{
                        "traditional_methods": "traditional prevention methods",
                        "local_expertise": "local agricultural expertise",
                        "community_resources": "community resources available",
                        "extension_services": "local extension service support"
                    }}
                }},
                "implementation_plan": {{
                    "phase_1_immediate": {{
                        "timeline": "0-30 days implementation",
                        "activities": ["immediate activities to implement"],
                        "resources_needed": ["resources required"],
                        "success_indicators": ["how to measure success"]
                    }},
                    "phase_2_short_term": {{
                        "timeline": "1-6 months implementation",
                        "activities": ["short-term activities"],
                        "resources_needed": ["resources required"],
                        "success_indicators": ["how to measure success"]
                    }},
                    "phase_3_long_term": {{
                        "timeline": "6+ months implementation",
                        "activities": ["long-term activities"],
                        "resources_needed": ["resources required"],
                        "success_indicators": ["how to measure success"]
                    }}
                }}
            }}

            Provide scientifically accurate, economically viable, and region-appropriate prevention strategies.
            """
            
            response = self.model.generate_content(prompt)
            
            try:
                prevention_strategies = json.loads(response.text)
                
                # Add metadata
                prevention_strategies["prevention_metadata"] = {
                    "timestamp": str(json.loads(json.dumps({}, default=str))),
                    "expertise_level": "ipm_specialist",
                    "disease_context": disease_name,
                    "confidence_level": confidence
                }
                
            except json.JSONDecodeError:
                prevention_strategies = {
                    "immediate_actions": {
                        "quarantine_measures": ["Isolate affected plants"],
                        "reasoning": response.text
                    },
                    "error": "Failed to parse detailed prevention strategies"
                }
            
            return prevention_strategies
            
        except Exception as e:
            return {
                "error": f"Prevention strategy generation failed: {str(e)}",
                "immediate_actions": {
                    "quarantine_measures": ["Consult agricultural extension service"]
                }
            }
    
    def get_comprehensive_report(self, image_path: str, farmer_info: Dict = None) -> Dict:
        """
        Generate a comprehensive analysis report combining all enhanced Gemini capabilities
        
        Args:
            image_path (str): Path to cotton leaf image
            farmer_info (Dict, optional): Farmer and farm information
            
        Returns:
            Dict: Comprehensive analysis report with detailed descriptions and prevention
        """
        try:
            print("🔬 Starting comprehensive cotton disease analysis...")
            
            # Step 1: Enhanced Disease Analysis
            print("📊 Analyzing disease with advanced Gemini training...")
            disease_analysis = self.analyze_cotton_disease(image_path)
            
            # Step 2: Comprehensive Fertilizer Recommendations
            print("🌱 Generating detailed fertilizer recommendations...")
            fertilizer_recommendations = self.get_fertilizer_recommendations(
                disease_analysis, 
                farmer_info.get("soil_conditions") if farmer_info else None
            )
            
            # Step 3: Comprehensive Prevention Strategies
            print("🛡️ Creating detailed prevention strategies...")
            prevention_strategies = self.get_prevention_strategies(
                disease_analysis,
                farmer_info.get("regional_info") if farmer_info else None
            )
            
            # Step 4: Generate Executive Summary
            print("📋 Generating executive summary...")
            executive_summary = self._generate_executive_summary(
                disease_analysis, fertilizer_recommendations, prevention_strategies
            )
            
            # Step 5: Generate Action Plan
            print("📅 Creating detailed action plan...")
            action_plan = self._generate_action_plan(
                disease_analysis, fertilizer_recommendations, prevention_strategies
            )
            
            # Step 6: Compile comprehensive report
            comprehensive_report = {
                "report_metadata": {
                    "timestamp": str(json.loads(json.dumps({}, default=str))),
                    "analysis_version": "gemini-enhanced-v2.0",
                    "expertise_level": "agricultural_pathologist",
                    "report_type": "comprehensive_cotton_disease_analysis"
                },
                "disease_analysis": disease_analysis,
                "fertilizer_recommendations": fertilizer_recommendations,
                "prevention_strategies": prevention_strategies,
                "executive_summary": executive_summary,
                "action_plan": action_plan,
                "farmer_information": farmer_info or {},
                "quality_assessment": self._assess_report_quality(
                    disease_analysis, fertilizer_recommendations, prevention_strategies
                )
            }
            
            print("✅ Comprehensive analysis completed successfully!")
            return comprehensive_report
            
        except Exception as e:
            error_msg = f"Comprehensive analysis failed: {str(e)}"
            print(f"❌ {error_msg}")
            return {
                "error": error_msg,
                "timestamp": str(json.loads(json.dumps({}, default=str))),
                "fallback_analysis": {
                    "disease_identification": {
                        "primary_disease": "analysis_error",
                        "confidence_percentage": 0,
                        "reasoning": "Analysis could not be completed due to technical error"
                    }
                }
            }
    
    def _generate_action_plan(self, disease_analysis: Dict, fertilizer_rec: Dict, prevention: Dict) -> Dict:
        """Generate detailed action plan based on analysis"""
        try:
            disease_name = disease_analysis.get("disease_identification", {}).get("primary_disease", "unknown")
            confidence = disease_analysis.get("disease_identification", {}).get("confidence_percentage", 0)
            
            prompt = f"""
            Create a detailed, actionable plan for a cotton farmer based on this comprehensive analysis:

            DISEASE ANALYSIS: {json.dumps(disease_analysis, indent=2)}
            FERTILIZER RECOMMENDATIONS: {json.dumps(fertilizer_rec, indent=2)}
            PREVENTION STRATEGIES: {json.dumps(prevention, indent=2)}

            Provide a farmer-friendly action plan in JSON format:

            {{
                "immediate_actions_24h": {{
                    "priority_1": "most urgent action to take within 24 hours",
                    "priority_2": "second most urgent action",
                    "priority_3": "third most urgent action",
                    "equipment_needed": ["equipment required for immediate actions"],
                    "supplies_needed": ["supplies to purchase immediately"],
                    "estimated_cost": "estimated cost of immediate actions"
                }},
                "week_1_plan": {{
                    "daily_schedule": {{
                        "day_1": "specific activities for day 1",
                        "day_2": "specific activities for day 2",
                        "day_3": "specific activities for day 3",
                        "day_4_7": "activities for rest of week"
                    }},
                    "monitoring_tasks": ["what to monitor daily"],
                    "application_schedule": ["when to apply treatments"],
                    "success_indicators": ["signs that actions are working"]
                }},
                "month_1_plan": {{
                    "weekly_goals": {{
                        "week_1": "goals for first week",
                        "week_2": "goals for second week",
                        "week_3": "goals for third week",
                        "week_4": "goals for fourth week"
                    }},
                    "treatment_schedule": ["scheduled treatments"],
                    "monitoring_protocol": ["monitoring activities"],
                    "adjustment_criteria": ["when to adjust the plan"]
                }},
                "seasonal_plan": {{
                    "pre_season": ["pre-season preparation activities"],
                    "growing_season": ["during-season management"],
                    "post_harvest": ["post-harvest activities"],
                    "next_season": ["preparation for next season"]
                }},
                "resource_requirements": {{
                    "financial": {{
                        "immediate_costs": "costs for immediate actions",
                        "monthly_costs": "ongoing monthly costs",
                        "seasonal_costs": "full season costs",
                        "roi_timeline": "when to expect returns"
                    }},
                    "human_resources": {{
                        "labor_requirements": "labor needed for implementation",
                        "expertise_required": ["required expertise levels"],
                        "training_needed": ["training requirements"]
                    }},
                    "equipment": {{
                        "immediate_needs": ["equipment needed immediately"],
                        "seasonal_needs": ["equipment for full season"],
                        "maintenance": ["equipment maintenance requirements"]
                    }}
                }},
                "success_metrics": {{
                    "short_term": ["metrics for first month"],
                    "medium_term": ["metrics for first season"],
                    "long_term": ["metrics for multiple seasons"],
                    "measurement_methods": ["how to measure success"]
                }},
                "contingency_plans": {{
                    "if_treatment_fails": "what to do if initial treatment doesn't work",
                    "if_disease_spreads": "what to do if disease spreads",
                    "if_weather_changes": "how to adapt to weather changes",
                    "if_resources_limited": "how to proceed with limited resources"
                }}
            }}

            Make the plan practical, actionable, and suitable for cotton farmers.
            """
            
            response = self.model.generate_content(prompt)
            
            try:
                action_plan = json.loads(response.text)
            except json.JSONDecodeError:
                action_plan = {
                    "immediate_actions_24h": {
                        "priority_1": "Consult local agricultural extension service",
                        "reasoning": response.text
                    }
                }
            
            return action_plan
            
        except Exception as e:
            return {
                "error": f"Action plan generation failed: {str(e)}",
                "immediate_actions_24h": {
                    "priority_1": "Contact agricultural expert for guidance"
                }
            }
    
    def _assess_report_quality(self, disease_analysis: Dict, fertilizer_rec: Dict, prevention: Dict) -> Dict:
        """Assess the overall quality of the comprehensive report"""
        quality_indicators = {
            "disease_analysis_complete": bool(disease_analysis.get("detailed_description")),
            "fertilizer_recommendations_detailed": bool(fertilizer_rec.get("nutritional_correction")),
            "prevention_strategies_comprehensive": bool(prevention.get("cultural_practices")),
            "economic_analysis_included": bool(fertilizer_rec.get("economic_analysis")) or bool(prevention.get("economic_considerations")),
            "actionable_recommendations": bool(disease_analysis.get("immediate_treatment")),
            "scientific_accuracy": any(term in str(disease_analysis).lower() for term in ["pathogen", "scientific", "xanthomonas", "fusarium"])
        }
        
        quality_score = sum(quality_indicators.values()) / len(quality_indicators)
        
        return {
            "overall_quality_score": quality_score,
            "quality_indicators": quality_indicators,
            "assessment": "excellent" if quality_score > 0.8 else "good" if quality_score > 0.6 else "needs_improvement",
            "recommendations": self._generate_quality_recommendations(quality_indicators)
        }
    
    def _generate_quality_recommendations(self, quality_indicators: Dict) -> List[str]:
        """Generate recommendations based on quality assessment"""
        recommendations = []
        
        if not quality_indicators["disease_analysis_complete"]:
            recommendations.append("Enhance disease analysis with more detailed descriptions")
        
        if not quality_indicators["fertilizer_recommendations_detailed"]:
            recommendations.append("Provide more detailed fertilizer recommendations")
        
        if not quality_indicators["prevention_strategies_comprehensive"]:
            recommendations.append("Expand prevention strategies with cultural practices")
        
        if not quality_indicators["economic_analysis_included"]:
            recommendations.append("Include economic analysis in recommendations")
        
        if not quality_indicators["actionable_recommendations"]:
            recommendations.append("Provide more actionable treatment recommendations")
        
        if not quality_indicators["scientific_accuracy"]:
            recommendations.append("Improve scientific accuracy of analysis")
        
        if not recommendations:
            recommendations.append("Report quality is excellent - no improvements needed")
        
        return recommendations
    
    def _generate_executive_summary(self, disease_analysis: Dict, fertilizer_rec: Dict, prevention: Dict) -> Dict:
        """Generate executive summary of all analyses"""
        try:
            disease_name = disease_analysis.get("disease_identification", {}).get("primary_disease", "unknown")
            confidence = disease_analysis.get("disease_identification", {}).get("confidence_percentage", 0)
            
            prompt = f"""
            Create an executive summary for a cotton farmer based on the following analysis:

            DISEASE ANALYSIS: {json.dumps(disease_analysis, indent=2)}
            FERTILIZER RECOMMENDATIONS: {json.dumps(fertilizer_rec, indent=2)}
            PREVENTION STRATEGIES: {json.dumps(prevention, indent=2)}

            Provide a farmer-friendly summary in JSON format:

            {{
                "key_findings": {{
                    "primary_issue": "main problem identified",
                    "urgency_level": "low/medium/high/critical",
                    "confidence_level": "how confident we are in the diagnosis"
                }},
                "immediate_actions": ["top 3 most important actions to take today"],
                "weekly_plan": ["actions for the next week"],
                "long_term_strategy": ["actions for the next month and beyond"],
                "economic_impact": {{
                    "potential_losses": "estimated losses if untreated",
                    "treatment_cost": "estimated cost of recommended treatment",
                    "recovery_timeline": "expected recovery time"
                }},
                "success_indicators": ["signs that treatment is working"],
                "when_to_seek_help": ["conditions that require professional consultation"]
            }}

            Make the language simple and actionable for farmers.
            """
            
            response = self.model.generate_content(prompt)
            
            try:
                summary = json.loads(response.text)
            except json.JSONDecodeError:
                summary = {
                    "key_findings": {
                        "primary_issue": disease_name,
                        "confidence_level": f"{confidence}%"
                    },
                    "reasoning": response.text
                }
            
            return summary
            
        except Exception as e:
            return {
                "error": f"Summary generation failed: {str(e)}",
                "basic_summary": f"Disease identified: {disease_name}"
            }

# Utility functions for integration with existing webapp
def setup_gemini_environment():
    """
    Setup instructions for Gemini API integration
    """
    instructions = """
    To use Gemini API integration:
    
    1. Get a Gemini API key from Google AI Studio:
       https://aistudio.google.com/app/apikey
    
    2. Set environment variable:
       Windows: set GEMINI_API_KEY=your_api_key_here
       Linux/Mac: export GEMINI_API_KEY=your_api_key_here
    
    3. Install required package:
       pip install google-generativeai
    
    4. Update requirements.txt with:
       google-generativeai>=0.3.0
    """
    return instructions

# Example usage
if __name__ == "__main__":
    # Example of how to use the Gemini integration
    print("Gemini Cotton Disease Analyzer")
    print("=" * 50)
    
    # Check if API key is available
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        print("⚠️  GEMINI_API_KEY environment variable not set!")
        print(setup_gemini_environment())
    else:
        print("✅ Gemini API key found")
        print("🔬 Ready for cotton disease analysis")
        
        # Initialize analyzer
        try:
            analyzer = GeminiCottonAnalyzer()
            print("✅ Gemini analyzer initialized successfully")
        except Exception as e:
            print(f"❌ Error initializing analyzer: {e}")