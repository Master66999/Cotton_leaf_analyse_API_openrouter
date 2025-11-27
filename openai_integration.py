"""
OpenAI GPT Integration for Cotton Disease Analysis
This module integrates OpenAI's GPT models for advanced image analysis,
crop identification, fertilizer recommendations, and prevention strategies.
"""

import openai
import base64
import os
import json
from typing import Dict, List, Optional
from PIL import Image
import io
import re

# Try to load environment variables from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv is optional

class OpenAICottonAnalyzer:
    """
    OpenAI-powered cotton disease analyzer that provides comprehensive analysis
    including disease identification, fertilizer recommendations, and prevention strategies.
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize OpenAI analyzer
        
        Args:
            api_key (str, optional): OpenAI API key. If None, will look for OPENAI_API_KEY env variable
        """
        # Reload environment variables to ensure we have the latest
        try:
            from dotenv import load_dotenv
            load_dotenv(override=True)
        except ImportError:
            pass

        # Set up API key
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        if not self.api_key:
            raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY environment variable or pass api_key parameter.")
        
        try:
            # Configure OpenAI with OpenRouter base URL
            self.client = openai.OpenAI(
                api_key=self.api_key,
                base_url="https://openrouter.ai/api/v1"
            )
            print("✅ OpenAI API configured successfully with OpenRouter")
            
            # List of models to try in order of preference
            # Include both OpenAI models through OpenRouter and other capable models
            # Also include some free/low-cost models as fallbacks
            models_to_try = [
                "openai/gpt-4o-mini",           # OpenAI GPT-4o mini
                "openai/gpt-4-turbo",           # OpenAI GPT-4 Turbo
                "openai/gpt-4-vision-preview",  # OpenAI GPT-4 Vision
                "openai/gpt-4",                 # OpenAI GPT-4
                "openai/gpt-3.5-turbo",         # OpenAI GPT-3.5 Turbo
                "anthropic/claude-3-haiku",     # Anthropic Claude 3 Haiku
                "anthropic/claude-3-sonnet",    # Anthropic Claude 3 Sonnet
                "google/gemini-pro",            # Google Gemini Pro
                "google/gemini-flash",          # Google Gemini Flash (cheaper)
                "google/gemini-pro-vision",     # Google Gemini Pro Vision
                "meta-llama/llama-3-70b-instruct", # Meta Llama 3 70B
                "meta-llama/llama-3-8b-instruct",  # Meta Llama 3 8B (cheaper)
                "mistralai/mistral-7b-instruct",   # Mistral 7B
                "mistralai/mistral-7b-instruct:nitro", # Mistral 7B with Nitro acceleration
                "microsoft/phi-3-mini-128k-instruct", # Microsoft Phi-3 Mini
                "microsoft/phi-3-medium-128k-instruct", # Microsoft Phi-3 Medium
                "openchat/openchat-7b",         # OpenChat 7B (free tier)
                "neversleep/noromaid-20b",      # Noromaid 20B (free tier)
                "pygmalionai/mythalion-13b",    # Mythalion 13B (free tier)
                "gryphe/mythomax-l2-13b",       # MythoMax 13B (free tier)
                "undi95/toppy-m-7b",            # Toppy M 7B (free tier)
                "lizpreciatior/lzlv_70b_fp16_hf" # LZLV 70B (free tier)
            ]
            
            # Test the connection with available models
            self.model_name = "unavailable"
            for model in models_to_try:
                try:
                    print(f"🔍 Testing model: {model}")
                    response = self.client.chat.completions.create(
                        model=model,
                        messages=[{"role": "user", "content": "Hello, are you working?"}],
                        max_tokens=10
                    )
                    print(f"✅ OpenAI API connection test successful with {model}")
                    self.model_name = model
                    break
                except Exception as e:
                    # Check if it's a credit error (402) or endpoint error (404/400)
                    error_str = str(e)
                    if "402" in error_str:
                        print(f"💳 {model} not available due to insufficient credits")
                    elif "404" in error_str or "400" in error_str:
                        print(f"⚠️  {model} not available: {error_str[:100]}...")
                    else:
                        print(f"⚠️  {model} not available: {error_str[:100]}...")
                    continue
            
            if self.model_name != "unavailable":
                print(f"✅ Using model: {self.model_name}")
            else:
                print("❌ No working AI models found")
                print("💡 Please check your API key and ensure you have access to models through OpenRouter")
                print("💡 Consider adding credits to your OpenRouter account or trying free-tier models")
                
        except Exception as e:
            print(f"❌ Error initializing OpenAI: {str(e)}")
            self.client = None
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
    
    def _prepare_image_for_openai(self, image_path: str) -> str:
        """
        Prepare image for OpenAI API
        
        Args:
            image_path (str): Path to the image file
            
        Returns:
            str: Base64 encoded image
        """
        try:
            # Open and process image
            with Image.open(image_path) as img:
                # Convert to RGB if necessary
                if img.mode != 'RGB':
                    img = img.convert('RGB')
                
                # Resize if too large (OpenAI has size limits)
                max_size = 1024
                if max(img.size) > max_size:
                    img.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
                
                # Convert to bytes
                img_byte_arr = io.BytesIO()
                img.save(img_byte_arr, format='JPEG', quality=85)
                img_byte_arr = img_byte_arr.getvalue()
                
                # Encode to base64
                img_base64 = base64.b64encode(img_byte_arr).decode('utf-8')
                
                return img_base64
                
        except Exception as e:
            raise Exception(f"Error preparing image for OpenAI: {str(e)}")
    
    def analyze_cotton_disease(self, image_path: str) -> Dict:
        """
        Comprehensive cotton disease analysis using OpenAI GPT-4 Vision
        
        Args:
            image_path (str): Path to the cotton leaf image
            
        Returns:
            Dict: Comprehensive analysis results with detailed descriptions and prevention
        """
        # Check if model is available
        if not self.client or self.model_name == "unavailable":
            return {
                "error": "OpenAI model not available",
                "disease_identification": {
                    "primary_disease": "error",
                    "confidence_percentage": 0,
                    "reasoning": "AI analysis service is not available. Please check your OpenRouter account credits."
                }
            }
        
        try:
            # Prepare image
            img_base64 = self._prepare_image_for_openai(image_path)
            
            # Create advanced prompt with domain expertise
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
            {json.dumps(self._load_cotton_knowledge(), indent=2)}

            TASK: Analyze the provided cotton leaf image with the precision of an expert pathologist. Consider disease progression stages, environmental factors, differential diagnosis, and regional disease patterns.

            Provide your analysis in this exact JSON format without any markdown code blocks:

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
            DO NOT wrap your response in code blocks. Return only the JSON object.
            """
            
            # Send request to OpenAI
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{img_base64}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=2048,
                temperature=0.1
            )
            
            # Parse response
            try:
                # Extract content from response
                content = response.choices[0].message.content
                
                # Remove markdown code blocks if present
                if content.startswith("```json"):
                    content = content[7:]  # Remove ```json
                if content.startswith("```"):
                    content = content[3:]  # Remove ```
                if content.endswith("```"):
                    content = content[:-3]  # Remove ```
                
                # Parse the JSON
                analysis_result = json.loads(content)
                
                # Add additional metadata
                analysis_result["analysis_metadata"] = {
                    "timestamp": str(json.loads(json.dumps({}, default=str))),
                    "model_version": f"{self.model_name}-enhanced",
                    "expertise_level": "agricultural_pathologist"
                }
                
            except json.JSONDecodeError as je:
                # If JSON parsing fails, create structured response from text
                print(f"JSON parsing failed: {str(je)}")
                print(f"Response content length: {len(response.choices[0].message.content)}")
                print(f"Response content preview: {response.choices[0].message.content[:200]}...")
                
                # Try to extract JSON from markdown code blocks
                content = response.choices[0].message.content
                if "```json" in content:
                    # Extract JSON from markdown code blocks
                    try:
                        json_start = content.find("```json") + 7
                        json_end = content.rfind("```")
                        if json_end > json_start:
                            json_str = content[json_start:json_end].strip()
                            analysis_result = json.loads(json_str)
                        else:
                            raise ValueError("Could not find closing ```")
                    except Exception as parse_error:
                        print(f"Failed to extract JSON from markdown: {str(parse_error)}")
                        # Try to extract valid JSON from the content
                        analysis_result = self._extract_valid_json(content)
                else:
                    # Try to extract valid JSON from the content
                    analysis_result = self._extract_valid_json(content)
                    
                    # If we still can't parse it, create a basic error response
                    if "error" in analysis_result:
                        analysis_result = {
                            "disease_identification": {
                                "primary_disease": "analysis_error",
                                "confidence_percentage": 0,
                                "reasoning": analysis_result.get("partial_content", "Analysis could not be completed due to technical error")
                            },
                            "detailed_description": {
                                "disease_overview": "Unable to parse detailed analysis",
                                "raw_response": content[:500] + "..." if len(content) > 500 else content
                            }
                        }
            
            return analysis_result
            
        except Exception as e:
            error_msg = f"OpenAI analysis failed: {str(e)}"
            print(f"❌ {error_msg}")
            return {
                "error": error_msg,
                "disease_identification": {
                    "primary_disease": "error",
                    "confidence_percentage": 0,
                    "reasoning": "Analysis could not be completed due to technical error"
                }
            }
    
    def get_fertilizer_recommendations(self, disease_info: Dict, soil_conditions: Dict = None) -> Dict:
        """
        Get comprehensive OpenAI-powered fertilizer recommendations with detailed analysis
        
        Args:
            disease_info (Dict): Disease identification results
            soil_conditions (Dict, optional): Soil condition information
            
        Returns:
            Dict: Comprehensive fertilizer recommendations
        """
        # Check if model is available
        if not self.client or self.model_name == "unavailable":
            return {
                "error": "OpenAI model not available",
                "recommendation": "AI analysis service is not available. Please check your OpenRouter account credits."
            }
        
        try:
            # Prepare context
            disease_name = disease_info.get("disease_identification", {}).get("primary_disease", "unknown")
            confidence = disease_info.get("disease_identification", {}).get("confidence_percentage", 0)
            scientific_name = disease_info.get("disease_identification", {}).get("scientific_name", "unknown")
            
            prompt = f"""
            You are Dr. AgriBot, a world-renowned agricultural nutritionist and soil scientist specializing in cotton crop management with 25+ years of experience. 

            DISEASE ANALYSIS CONTEXT:
            - Primary Disease: {disease_name}
            - Scientific Name: {scientific_name}
            - Confidence Level: {confidence}%
            - Detailed Analysis: {json.dumps(disease_info, indent=2)}

            SOIL CONDITIONS (if available):
            {json.dumps(soil_conditions or {}, indent=2)}

            Provide comprehensive fertilizer recommendations in this exact JSON format without any markdown code blocks:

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
            DO NOT wrap your response in code blocks. Return only the JSON object.
            """
            
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=2048,
                temperature=0.1
            )
            
            try:
                # Extract content from response
                content = response.choices[0].message.content
                
                # Remove markdown code blocks if present
                if content.startswith("```json"):
                    content = content[7:]  # Remove ```json
                if content.startswith("```"):
                    content = content[3:]  # Remove ```
                if content.endswith("```"):
                    content = content[:-3]  # Remove ```
                
                fertilizer_recommendations = json.loads(content)
                
                # Add metadata
                fertilizer_recommendations["recommendation_metadata"] = {
                    "timestamp": str(json.loads(json.dumps({}, default=str))),
                    "expertise_level": "agricultural_nutritionist",
                    "disease_context": disease_name,
                    "model_version": self.model_name
                }
                
                return fertilizer_recommendations
                
            except json.JSONDecodeError as je:
                print(f"JSON parsing failed for fertilizer recommendations: {str(je)}")
                print(f"Response content length: {len(response.choices[0].message.content)}")
                print(f"Response content preview: {response.choices[0].message.content[:200]}...")
                
                # Try to extract JSON from markdown code blocks
                content = response.choices[0].message.content
                if "```json" in content:
                    # Extract JSON from markdown code blocks
                    try:
                        json_start = content.find("```json") + 7
                        json_end = content.rfind("```")
                        if json_end > json_start:
                            json_str = content[json_start:json_end].strip()
                            fertilizer_recommendations = json.loads(json_str)
                            
                            # Add metadata
                            fertilizer_recommendations["recommendation_metadata"] = {
                                "timestamp": str(json.loads(json.dumps({}, default=str))),
                                "expertise_level": "agricultural_nutritionist",
                                "disease_context": disease_name,
                                "model_version": self.model_name
                            }
                            
                            return fertilizer_recommendations
                        else:
                            raise ValueError("Could not find closing ```")
                    except Exception as parse_error:
                        print(f"Failed to extract JSON from markdown: {str(parse_error)}")
                        # Try to extract valid JSON from the content
                        fertilizer_recommendations = self._extract_valid_json(content)
                        if "error" not in fertilizer_recommendations:
                            # Add metadata if we successfully extracted JSON
                            fertilizer_recommendations["recommendation_metadata"] = {
                                "timestamp": str(json.loads(json.dumps({}, default=str))),
                                "expertise_level": "agricultural_nutritionist",
                                "disease_context": disease_name,
                                "model_version": self.model_name
                            }
                        else:
                            # Add error information
                            fertilizer_recommendations["recommendation_metadata"] = {
                                "timestamp": str(json.loads(json.dumps({}, default=str))),
                                "expertise_level": "agricultural_nutritionist",
                                "disease_context": disease_name,
                                "model_version": self.model_name,
                                "parsing_error": str(parse_error)
                            }
                        return fertilizer_recommendations
                else:
                    # Try to extract valid JSON from the content
                    fertilizer_recommendations = self._extract_valid_json(content)
                    if "error" not in fertilizer_recommendations:
                        # Add metadata if we successfully extracted JSON
                        fertilizer_recommendations["recommendation_metadata"] = {
                            "timestamp": str(json.loads(json.dumps({}, default=str))),
                            "expertise_level": "agricultural_nutritionist",
                            "disease_context": disease_name,
                            "model_version": self.model_name
                        }
                    else:
                        # Add error information and create a basic response
                        fertilizer_recommendations = {
                            "disease_specific_nutrition": {
                                "pathogen_impact": "Pathogen affects nutrient uptake",
                                "nutrient_deficiencies": ["Nitrogen", "Potassium", "Phosphorus"],
                                "recovery_nutrition": "Balanced fertilization to support plant recovery"
                            },
                            "immediate_treatment": {
                                "primary_fertilizer": "Balanced NPK fertilizer",
                                "application_rate": "Follow manufacturer recommendations",
                                "application_method": "Soil application around plant base"
                            },
                            "error": "Failed to parse fertilizer recommendations due to incomplete response",
                            "raw_response_preview": content[:500] + "..." if len(content) > 500 else content,
                            "recommendation_metadata": {
                                "timestamp": str(json.loads(json.dumps({}, default=str))),
                                "expertise_level": "agricultural_nutritionist",
                                "disease_context": disease_name,
                                "model_version": self.model_name,
                                "parsing_error": str(je)
                            }
                        }
                        
                    return fertilizer_recommendations
        except Exception as e:
            return {
                "error": f"Fertilizer recommendations failed: {str(e)}",
                "recommendation_metadata": {
                    "timestamp": str(json.loads(json.dumps({}, default=str))),
                    "expertise_level": "agricultural_nutritionist",
                    "disease_context": "unknown",
                    "model_version": self.model_name
                }
            }
    
    def get_prevention_strategies(self, disease_info: Dict, regional_info: Dict = None) -> Dict:
        """
        Get comprehensive prevention strategies from OpenAI with detailed analysis
        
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

            DISEASE ANALYSIS CONTEXT:
            - Primary Disease: {disease_name}
            - Scientific Name: {scientific_name}
            - Confidence Level: {confidence}%
            - Detailed Analysis: {json.dumps(disease_info, indent=2)}

            REGIONAL FARMING CONTEXT:
            {json.dumps(regional_info or {}, indent=2)}

            Provide comprehensive prevention strategies in this exact JSON format without any markdown code blocks:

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
            DO NOT wrap your response in code blocks. Return only the JSON object.
            """
            
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=2048,
                temperature=0.1
            )
            
            try:
                # Extract content from response
                content = response.choices[0].message.content
                
                # Remove markdown code blocks if present
                if content.startswith("```json"):
                    content = content[7:]  # Remove ```json
                if content.startswith("```"):
                    content = content[3:]  # Remove ```
                if content.endswith("```"):
                    content = content[:-3]  # Remove ```
                
                prevention_strategies = json.loads(content)
                
                # Add metadata
                prevention_strategies["prevention_metadata"] = {
                    "timestamp": str(json.loads(json.dumps({}, default=str))),
                    "expertise_level": "ipm_specialist",
                    "disease_context": disease_name,
                    "confidence_level": confidence
                }
                
            except json.JSONDecodeError as je:
                print(f"JSON parsing failed for prevention strategies: {str(je)}")
                print(f"Response content length: {len(response.choices[0].message.content)}")
                print(f"Response content preview: {response.choices[0].message.content[:200]}...")
                
                # Try to extract JSON from markdown code blocks
                content = response.choices[0].message.content
                if "```json" in content:
                    # Extract JSON from markdown code blocks
                    try:
                        json_start = content.find("```json") + 7
                        json_end = content.rfind("```")
                        if json_end > json_start:
                            json_str = content[json_start:json_end].strip()
                            prevention_strategies = json.loads(json_str)
                            
                            # Add metadata
                            prevention_strategies["prevention_metadata"] = {
                                "timestamp": str(json.loads(json.dumps({}, default=str))),
                                "expertise_level": "ipm_specialist",
                                "disease_context": disease_name,
                                "confidence_level": confidence
                            }
                            
                            return prevention_strategies
                        else:
                            raise ValueError("Could not find closing ```")
                    except Exception as parse_error:
                        print(f"Failed to extract JSON from markdown: {str(parse_error)}")
                        # Try to extract valid JSON from the content
                        prevention_strategies = self._extract_valid_json(content)
                        if "error" not in prevention_strategies:
                            # Add metadata if we successfully extracted JSON
                            prevention_strategies["prevention_metadata"] = {
                                "timestamp": str(json.loads(json.dumps({}, default=str))),
                                "expertise_level": "ipm_specialist",
                                "disease_context": disease_name,
                                "confidence_level": confidence
                            }
                        else:
                            # Add error information
                            prevention_strategies["prevention_metadata"] = {
                                "timestamp": str(json.loads(json.dumps({}, default=str))),
                                "expertise_level": "ipm_specialist",
                                "disease_context": disease_name,
                                "confidence_level": confidence,
                                "parsing_error": str(parse_error)
                            }
                        return prevention_strategies
                else:
                    # Try to extract valid JSON from the content
                    prevention_strategies = self._extract_valid_json(content)
                    if "error" not in prevention_strategies:
                        # Add metadata if we successfully extracted JSON
                        prevention_strategies["prevention_metadata"] = {
                            "timestamp": str(json.loads(json.dumps({}, default=str))),
                            "expertise_level": "ipm_specialist",
                            "disease_context": disease_name,
                            "confidence_level": confidence
                        }
                    else:
                        # Add error information and create a basic response
                        prevention_strategies = {
                            "immediate_actions": {
                                "quarantine_measures": ["Isolate affected plants"],
                                "sanitation": ["Remove and destroy infected plant material"],
                                "plant_care": ["Reduce plant stress through proper care"]
                            },
                            "cultural_practices": {
                                "crop_rotation": {
                                    "recommended_rotation": "Rotate cotton with non-host crops",
                                    "alternative_crops": ["Legumes", "Cereals"]
                                },
                                "planting_practices": {
                                    "spacing": "Maintain proper spacing between plants",
                                    "timing": "Plant early to avoid peak pest periods"
                                }
                            },
                            "error": "Failed to parse detailed prevention strategies due to incomplete response",
                            "raw_response_preview": content[:500] + "..." if len(content) > 500 else content,
                            "prevention_metadata": {
                                "timestamp": str(json.loads(json.dumps({}, default=str))),
                                "expertise_level": "ipm_specialist",
                                "disease_context": disease_name,
                                "confidence_level": confidence,
                                "parsing_error": str(je)
                            }
                        }
            
            return prevention_strategies
            
        except Exception as e:
            return {
                "error": f"Prevention strategy generation failed: {str(e)}",
                "immediate_actions": {
                    "quarantine_measures": ["Consult agricultural extension service"]
                },
                "recommendation": "AI analysis service is not available. Please check your OpenRouter account credits."
            }
    
    def get_comprehensive_report(self, image_path: str, farmer_info: Dict = None) -> Dict:
        """
        Generate a comprehensive analysis report combining all enhanced OpenAI capabilities
        
        Args:
            image_path (str): Path to cotton leaf image
            farmer_info (Dict, optional): Farmer and farm information
            
        Returns:
            Dict: Comprehensive analysis report with detailed descriptions and prevention
        """
        try:
            print("🔬 Starting comprehensive cotton disease analysis...")
            
            # Step 1: Enhanced Disease Analysis
            print("📊 Analyzing disease with advanced OpenAI training...")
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
                    "analysis_version": "openai-enhanced-v2.0",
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
                        "reasoning": "Analysis could not be completed due to technical error. Please check your OpenRouter account credits."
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

            Provide a farmer-friendly action plan in JSON format without any markdown code blocks:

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
            DO NOT wrap your response in code blocks. Return only the JSON object.
            """
            
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=2048,
                temperature=0.1
            )
            
            try:
                # Extract content from response
                content = response.choices[0].message.content
                
                # Remove markdown code blocks if present
                if content.startswith("```json"):
                    content = content[7:]  # Remove ```json
                if content.startswith("```"):
                    content = content[3:]  # Remove ```
                if content.endswith("```"):
                    content = content[:-3]  # Remove ```
                
                action_plan = json.loads(content)
            except json.JSONDecodeError as je:
                print(f"JSON parsing failed for action plan: {str(je)}")
                print(f"Response content length: {len(response.choices[0].message.content)}")
                print(f"Response content preview: {response.choices[0].message.content[:200]}...")
                
                # Try to extract JSON from markdown code blocks
                content = response.choices[0].message.content
                if "```json" in content:
                    # Extract JSON from markdown code blocks
                    try:
                        json_start = content.find("```json") + 7
                        json_end = content.rfind("```")
                        if json_end > json_start:
                            json_str = content[json_start:json_end].strip()
                            action_plan = json.loads(json_str)
                            return action_plan
                        else:
                            raise ValueError("Could not find closing ```")
                    except Exception as parse_error:
                        print(f"Failed to extract JSON from markdown: {str(parse_error)}")
                        # Try to extract valid JSON from the content
                        action_plan = self._extract_valid_json(content)
                        if "error" not in action_plan:
                            return action_plan
                        else:
                            # Create a basic error response
                            action_plan = {
                                "immediate_actions_24h": {
                                    "priority_1": "Consult local agricultural extension service",
                                    "reasoning": action_plan.get("partial_content", "Incomplete response received from AI model")
                                }
                            }
                else:
                    # Try to extract valid JSON from the content
                    action_plan = self._extract_valid_json(content)
                    if "error" in action_plan:
                        # If we still can't parse it, create a basic error response
                        action_plan = {
                            "immediate_actions_24h": {
                                "priority_1": "Consult local agricultural extension service",
                                "reasoning": "Incomplete response received from AI model"
                            },
                            "error": "Failed to generate complete action plan due to incomplete response"
                        }
            
            return action_plan
            
        except Exception as e:
            return {
                "error": f"Action plan generation failed: {str(e)}",
                "immediate_actions_24h": {
                    "priority_1": "Contact agricultural expert for guidance"
                },
                "recommendation": "AI analysis service is not available. Please check your OpenRouter account credits."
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

            Provide a farmer-friendly summary in JSON format without any markdown code blocks:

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
            DO NOT wrap your response in code blocks. Return only the JSON object.
            """
            
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=1024,
                temperature=0.1
            )
            
            try:
                # Extract content from response
                content = response.choices[0].message.content
                
                # Remove markdown code blocks if present
                if content.startswith("```json"):
                    content = content[7:]  # Remove ```json
                if content.startswith("```"):
                    content = content[3:]  # Remove ```
                if content.endswith("```"):
                    content = content[:-3]  # Remove ```
                
                summary = json.loads(content)
            except json.JSONDecodeError as je:
                print(f"JSON parsing failed for executive summary: {str(je)}")
                print(f"Response content length: {len(response.choices[0].message.content)}")
                print(f"Response content preview: {response.choices[0].message.content[:200]}...")
                
                # Try to extract JSON from markdown code blocks
                content = response.choices[0].message.content
                if "```json" in content:
                    # Extract JSON from markdown code blocks
                    try:
                        json_start = content.find("```json") + 7
                        json_end = content.rfind("```")
                        if json_end > json_start:
                            json_str = content[json_start:json_end].strip()
                            summary = json.loads(json_str)
                            return summary
                        else:
                            raise ValueError("Could not find closing ```")
                    except Exception as parse_error:
                        print(f"Failed to extract JSON from markdown: {str(parse_error)}")
                        # Try to extract valid JSON from the content
                        summary = self._extract_valid_json(content)
                        if "error" not in summary:
                            return summary
                        else:
                            # Create a basic error response
                            summary = {
                                "key_findings": {
                                    "primary_issue": disease_name,
                                    "confidence_level": f"{confidence}%"
                                },
                                "reasoning": summary.get("partial_content", content)
                            }
                else:
                    # Try to extract valid JSON from the content
                    summary = self._extract_valid_json(content)
                    if "error" in summary:
                        # If we still can't parse it, create a basic error response
                        summary = {
                            "key_findings": {
                                "primary_issue": disease_name or "Unknown disease",
                                "confidence_level": f"{confidence}%"
                            },
                            "immediate_actions": ["Consult agricultural expert for guidance"],
                            "error": "Failed to generate complete summary due to incomplete response"
                        }
            
            return summary
            
        except Exception as e:
            return {
                "error": f"Summary generation failed: {str(e)}",
                "basic_summary": f"Disease identified: {disease_name}",
                "recommendation": "AI analysis service is not available. Please check your OpenRouter account credits."
            }
    
    def _extract_valid_json(self, text: str) -> Dict:
        """
        Extract valid JSON from potentially incomplete text.
        This method attempts to find and parse the longest valid JSON object in the text.
        
        Args:
            text (str): Potentially incomplete JSON text
            
        Returns:
            Dict: Parsed JSON object or error response
        """
        # First try to parse the entire text
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            pass
        
        # Try to find JSON objects in the text using regex
        # Look for JSON objects that start with { and end with }
        json_objects = re.findall(r'\{[^{}]*?(?:\{[^{}]*?\}[^{}]*?)*\}', text, re.DOTALL)
        
        # Filter out very short objects that are likely just fragments
        json_objects = [obj for obj in json_objects if len(obj) > 100]
        
        # Sort by length (descending) to prioritize longer objects
        json_objects = sorted(json_objects, key=len, reverse=True)
        
        # Try to parse each JSON object
        for json_str in json_objects[:10]:  # Try top 10 longest objects
            try:
                # Try to parse this JSON object
                parsed = json.loads(json_str)
                if isinstance(parsed, dict):
                    # If this looks like a complete response (has top-level keys we expect), return it
                    expected_keys = ["disease_epidemiology", "immediate_actions", "cultural_practices", 
                                   "biological_control", "chemical_prevention", "monitoring_program",
                                   "seasonal_management", "economic_considerations", "regional_adaptations"]
                    found_keys = [key for key in expected_keys if key in parsed]
                    if len(found_keys) >= 3:  # If we found at least 3 expected top-level keys
                        print(f"✅ Extracted JSON with {len(found_keys)} expected sections: {found_keys}")
                        return parsed
                    # If it's a nested object with substantial content, still return it
                    elif len(json_str) > 500:  # Arbitrary threshold for substantial content
                        print(f"✅ Extracted substantial nested JSON object (length: {len(json_str)})")
                        return parsed
            except json.JSONDecodeError as e:
                continue
        
        # If we still can't find a valid JSON object, try a different approach
        # Look for the beginning of a complete response structure
        try:
            # Try to find and reconstruct a partial response
            if '"disease_epidemiology"' in text and '"immediate_actions"' in text:
                # Create a partial response with what we can extract
                partial_response = {}
                
                # Try to extract each major section
                sections = [
                    "disease_epidemiology", "immediate_actions", "cultural_practices",
                    "biological_control", "chemical_prevention", "monitoring_program",
                    "seasonal_management", "economic_considerations", "regional_adaptations",
                    "implementation_plan"
                ]
                
                for section in sections:
                    # Look for the section in the text
                    section_start = text.find(f'"{section}"')
                    if section_start != -1:
                        # Try to find the end of this section by looking for the next top-level key or end of object
                        next_section_starts = [text.find(f'"{next_section}"', section_start + 1) 
                                             for next_section in sections if next_section != section]
                        next_section_starts = [pos for pos in next_section_starts if pos != -1]
                        
                        if next_section_starts:
                            section_end = min(next_section_starts)
                        else:
                            section_end = len(text)
                        
                        # Extract the section content
                        section_text = text[section_start:section_end]
                        
                        # Try to parse just this section
                        # Look for the colon and the opening brace
                        colon_pos = section_text.find(':')
                        if colon_pos != -1:
                            section_content_start = section_text.find('{', colon_pos)
                            if section_content_start != -1:
                                # Try to balance the braces to find the end
                                brace_count = 1
                                section_content_end = section_content_start + 1
                                
                                while brace_count > 0 and section_content_end < len(section_text):
                                    if section_text[section_content_end] == '{':
                                        brace_count += 1
                                    elif section_text[section_content_end] == '}':
                                        brace_count -= 1
                                    section_content_end += 1
                                
                                if brace_count == 0:
                                    section_json = section_text[section_content_start:section_content_end]
                                    try:
                                        section_data = json.loads(section_json)
                                        partial_response[section] = section_data
                                    except json.JSONDecodeError:
                                        pass
                
                if partial_response:
                    print(f"✅ Constructed partial response with {len(partial_response)} sections")
                    return partial_response
        except Exception as e:
            print(f"⚠️  Failed to construct partial response: {str(e)}")
        
        # If we still can't find a valid JSON object, return an error response
        return {
            "error": "Unable to extract valid JSON from response",
            "partial_content": text[:500] + "..." if len(text) > 500 else text,
            "extraction_method": "regex_fallback"
        }

# Utility functions for integration with existing webapp
def setup_openai_environment():
    """
    Setup instructions for OpenAI API integration
    """
    instructions = """
    To use OpenAI API integration:
    
    1. Get an OpenAI API key from https://platform.openai.com/api-keys
    
    2. Set environment variable:
       Windows: set OPENAI_API_KEY=your_api_key_here
       Linux/Mac: export OPENAI_API_KEY=your_api_key_here
    
    3. Install required package:
       pip install openai
    
    4. Update requirements.txt with:
       openai>=1.0.0
    """
    return instructions

# Example usage
if __name__ == "__main__":
    # Example of how to use the OpenAI integration
    print("OpenAI Cotton Disease Analyzer")
    print("=" * 50)
    
    # Check if API key is available
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("⚠️  OPENAI_API_KEY environment variable not set!")
        print(setup_openai_environment())