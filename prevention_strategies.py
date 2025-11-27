"""
Prevention Strategies Module for Cotton Disease Management - Enhanced with OpenAI GPT
"""

import os
import json

class PreventionStrategiesManager:
    """
    Provides comprehensive prevention strategies for cotton diseases using OpenAI GPT
    """
    
    def __init__(self):
        """
        Initialize the prevention strategies manager with OpenAI integration
        """
        self.base_strategies = self._load_base_strategies()
        
        # Don't initialize OpenAI analyzer here to prevent circular imports
        # It will be initialized when needed in the _openai_prevention_strategies method
        self.openai_analyzer = None
        self.use_openai = bool(os.getenv('OPENAI_API_KEY'))
        if self.use_openai:
            print("ℹ️  OpenAI GPT will be used for prevention strategies when needed")
        else:
            print("ℹ️  Using fallback prevention strategies (no OpenAI API key)")
    
    def _load_base_strategies(self):
        """
        Load base prevention strategies for different diseases and scenarios
        """
        return {
            "bacterial_blight": {
                "immediate_actions": [
                    "Remove and destroy infected plant parts immediately",
                    "Isolate affected areas to prevent spread",
                    "Apply copper-based bactericide spray"
                ],
                "cultural_practices": {
                    "spacing": "Maintain 30-45cm spacing between plants",
                    "irrigation": "Use drip irrigation instead of overhead watering",
                    "sanitation": "Clean tools between plants with alcohol"
                },
                "long_term": [
                    "Implement 3-year crop rotation",
                    "Use certified disease-free seeds",
                    "Improve field drainage"
                ]
            },
            "curl_virus": {
                "immediate_actions": [
                    "Control whitefly populations immediately",
                    "Remove infected plants and destroy",
                    "Install yellow sticky traps"
                ],
                "cultural_practices": {
                    "timing": "Plant during periods of low whitefly activity",
                    "barriers": "Use reflective mulches to repel whiteflies",
                    "monitoring": "Weekly whitefly population monitoring"
                },
                "long_term": [
                    "Plant virus-resistant varieties",
                    "Maintain field sanitation year-round",
                    "Establish whitefly monitoring program"
                ]
            },
            "fusarium_wilt": {
                "immediate_actions": [
                    "Remove wilted plants including roots",
                    "Avoid working in wet soil conditions",
                    "Apply Trichoderma-based soil treatment"
                ],
                "cultural_practices": {
                    "rotation": "Rotate with non-host crops for 3-4 years",
                    "drainage": "Improve soil drainage systems",
                    "ph_management": "Maintain soil pH between 6.0-7.5"
                },
                "long_term": [
                    "Use Fusarium-resistant varieties",
                    "Build soil organic matter content",
                    "Implement integrated soil health program"
                ]
            },
            "healthy": {
                "maintenance": [
                    "Continue regular monitoring schedule",
                    "Maintain optimal nutrition program",
                    "Keep field sanitation practices"
                ],
                "preventive_measures": [
                    "Apply preventive fungicide during humid periods",
                    "Monitor for early disease symptoms",
                    "Maintain proper plant spacing"
                ],
                "optimization": [
                    "Fine-tune irrigation schedule",
                    "Optimize fertilizer application timing",
                    "Plan for seasonal pest management"
                ]
            }
        }
    
    def get_prevention_strategies(self, disease_class, disease_analysis=None, regional_info=None, farm_conditions=None):
        """
        Get comprehensive prevention strategies using OpenAI GPT or fallback
        
        Args:
            disease_class (str): Disease class name
            disease_analysis (dict, optional): Full disease analysis from OpenAI
            regional_info (dict, optional): Regional farming information
            farm_conditions (dict, optional): Farm-specific conditions
            
        Returns:
            dict: Comprehensive prevention strategies
        """
        if self.use_openai and disease_analysis:
            return self._openai_prevention_strategies(
                disease_class, disease_analysis, regional_info, farm_conditions
            )
        else:
            return self._fallback_prevention_strategies(disease_class)
    
    def _openai_prevention_strategies(self, disease_class, disease_analysis, regional_info=None, farm_conditions=None):
        """
        Get advanced prevention strategies using OpenAI GPT
        
        Args:
            disease_class (str): Disease class name
            disease_analysis (dict): Complete disease analysis
            regional_info (dict, optional): Regional information
            farm_conditions (dict, optional): Farm conditions
            
        Returns:
            dict: Comprehensive prevention strategies from OpenAI
        """
        try:
            # Import OpenAI analyzer here to prevent circular imports
            from openai_integration import OpenAICottonAnalyzer
            
            # Initialize OpenAI analyzer if not already done
            if self.openai_analyzer is None:
                try:
                    self.openai_analyzer = OpenAICottonAnalyzer()
                    print("✅ OpenAI GPT initialized for prevention strategies")
                except Exception as e:
                    print(f"❌ Failed to initialize OpenAI GPT: {e}")
                    return self._fallback_prevention_strategies(disease_class)
            
            # Get OpenAI-powered prevention strategies
            openai_strategies = self.openai_analyzer.get_prevention_strategies(
                disease_analysis, regional_info
            )
            
            # Combine with base strategies for safety
            base_strategies = self._fallback_prevention_strategies(disease_class)
            
            # Create enhanced strategies structure
            enhanced_strategies = {
                "disease_class": disease_class,
                "openai_analysis": openai_strategies,
                "base_strategies": base_strategies,
                "source": "OpenAI GPT + Database",
                "confidence": "High (AI-Powered)",
                "regional_adaptation": regional_info or {},
                "farm_specific": farm_conditions or {}
            }
            
            # Extract and organize key information from OpenAI response
            if "immediate_actions" in openai_strategies:
                enhanced_strategies["priority_actions"] = openai_strategies["immediate_actions"]
            
            if "cultural_practices" in openai_strategies:
                enhanced_strategies["best_practices"] = openai_strategies["cultural_practices"]
            
            if "monitoring_program" in openai_strategies:
                enhanced_strategies["monitoring_schedule"] = openai_strategies["monitoring_program"]
            
            if "seasonal_management" in openai_strategies:
                enhanced_strategies["seasonal_plan"] = openai_strategies["seasonal_management"]
            
            if "economic_considerations" in openai_strategies:
                enhanced_strategies["cost_benefit"] = openai_strategies["economic_considerations"]
            
            # Add implementation timeline
            enhanced_strategies["implementation_timeline"] = self._create_implementation_timeline(
                openai_strategies, disease_class
            )
            
            return enhanced_strategies
            
        except Exception as e:
            print(f"OpenAI prevention strategies failed: {e}")
            # Return fallback with error information
            fallback = self._fallback_prevention_strategies(disease_class)
            fallback["openai_error"] = str(e)
            fallback["source"] = "Fallback (OpenAI failed)"
            return fallback
    
    def _fallback_prevention_strategies(self, disease_class):
        """
        Fallback prevention strategies method
        
        Args:
            disease_class (str): Disease class name
            
        Returns:
            dict: Basic prevention strategies
        """
        if disease_class in self.base_strategies:
            strategies = self.base_strategies[disease_class].copy()
        else:
            strategies = self.base_strategies["healthy"].copy()
        
        strategies.update({
            "source": "Database Lookup",
            "confidence": "Standard",
            "disease_class": disease_class
        })
        
        return strategies
    
    def _create_implementation_timeline(self, openai_strategies, disease_class):
        """
        Create implementation timeline from OpenAI strategies
        
        Args:
            openai_strategies (dict): OpenAI prevention strategies
            disease_class (str): Disease class
            
        Returns:
            dict: Implementation timeline
        """
        timeline = {
            "immediate": [],
            "week_1": [],
            "week_2_4": [],
            "month_2_3": [],
            "long_term": []
        }
        
        # Extract timeline information from OpenAI response
        if "immediate_actions" in openai_strategies:
            immediate_actions = openai_strategies["immediate_actions"]
            if isinstance(immediate_actions, dict):
                for key, actions in immediate_actions.items():
                    if isinstance(actions, list):
                        timeline["immediate"].extend(actions)
                    else:
                        timeline["immediate"].append(str(actions))
            elif isinstance(immediate_actions, list):
                timeline["immediate"] = immediate_actions
        
        if "seasonal_management" in openai_strategies:
            seasonal = openai_strategies["seasonal_management"]
            if "pre_season" in seasonal:
                timeline["week_1"].extend(seasonal["pre_season"] if isinstance(seasonal["pre_season"], list) else [seasonal["pre_season"]])
            if "growing_season" in seasonal:
                timeline["week_2_4"].extend(seasonal["growing_season"] if isinstance(seasonal["growing_season"], list) else [seasonal["growing_season"]])
            if "post_harvest" in seasonal:
                timeline["long_term"].extend(seasonal["post_harvest"] if isinstance(seasonal["post_harvest"], list) else [seasonal["post_harvest"]])
        
        # Add default actions if timeline is empty
        if not any(timeline.values()):
            if disease_class in self.base_strategies:
                base = self.base_strategies[disease_class]
                timeline["immediate"] = base.get("immediate_actions", [])
                timeline["long_term"] = base.get("long_term", [])
        
        return timeline
    
    def get_integrated_management_plan(self, disease_analysis, fertilizer_recommendations, crop_info):
        """
        Create an integrated management plan combining prevention, treatment, and nutrition
        
        Args:
            disease_analysis (dict): Disease analysis results
            fertilizer_recommendations (dict): Fertilizer recommendations
            crop_info (dict): Crop identification information
            
        Returns:
            dict: Integrated management plan
        """
        disease_class = disease_analysis.get("disease_identification", {}).get("primary_disease", "unknown")
        
        # Get prevention strategies
        prevention_strategies = self.get_prevention_strategies(disease_class, disease_analysis)
        
        # Create integrated plan
        integrated_plan = {
            "overview": {
                "disease": disease_class,
                "severity": disease_analysis.get("visual_symptoms", {}).get("severity_level", "unknown"),
                "crop_health": crop_info.get("gemini_analysis", {}).get("overall_health", "unknown"),
                "plan_type": "Integrated Disease Management"
            },
            "immediate_response": {
                "disease_control": prevention_strategies.get("priority_actions", {}).get("quarantine_measures", []),
                "plant_care": prevention_strategies.get("priority_actions", {}).get("plant_care", []),
                "fertilizer_application": fertilizer_recommendations.get("gemini_analysis", {}).get("immediate_treatment", {})
            },
            "weekly_plan": {
                "week_1": {
                    "prevention": prevention_strategies.get("implementation_timeline", {}).get("week_1", []),
                    "nutrition": "Apply immediate treatment fertilizers",
                    "monitoring": "Daily symptom monitoring"
                },
                "week_2_4": {
                    "prevention": prevention_strategies.get("implementation_timeline", {}).get("week_2_4", []),
                    "nutrition": "Follow fertilizer application schedule",
                    "monitoring": "Bi-weekly assessment"
                }
            },
            "long_term_strategy": {
                "prevention": prevention_strategies.get("implementation_timeline", {}).get("long_term", []),
                "soil_health": fertilizer_recommendations.get("gemini_analysis", {}).get("soil_amendments", {}),
                "crop_rotation": "Plan next season crop rotation"
            },
            "success_metrics": {
                "symptom_reduction": "Target 50% symptom reduction in 2 weeks",
                "plant_recovery": "Expect visible improvement in 1-2 weeks",
                "yield_protection": "Minimize yield loss to less than 10%"
            }
        }
        
        return integrated_plan

# Example usage and testing
if __name__ == "__main__":
    # Example of how to use the Prevention Strategies Manager
    print("Prevention Strategies Manager for Cotton Disease")
    print("=" * 50)
    
    # Check if API key is available
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        print("⚠️  GEMINI_API_KEY environment variable not set!")
        print("Using fallback prevention strategies...")
    else:
        print("✅ Gemini API key found")
        print("🛡️  Ready for AI-powered prevention strategies")
    
    # Initialize manager
    try:
        manager = PreventionStrategiesManager()
        print("✅ Prevention strategies manager initialized successfully")
        
        # Test with sample disease
        sample_disease = "bacterial_blight"
        strategies = manager.get_prevention_strategies(sample_disease)
        print(f"📋 Sample strategies for {sample_disease}:")
        print(f"   Source: {strategies.get('source', 'Unknown')}")
        print(f"   Actions: {len(strategies.get('immediate_actions', []))} immediate actions")
        
    except Exception as e:
        print(f"❌ Error initializing manager: {e}")