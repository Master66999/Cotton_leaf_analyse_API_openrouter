"""
Cotton Disease Analyzer - Enhanced with OpenAI GPT Integration
Integrates with existing CNN/YOLO models and advanced LLM analysis
"""

import torch
import torch.nn as nn
import torchvision.transforms as transforms
from PIL import Image
import os
import random
import json

# Import enhanced modules with OpenAI integration
from shadow_removal import preprocess_image_for_analysis
from dataset_expander import DatasetExpander
from fertilizer_recommender import FertilizerRecommender
from crop_identifier import CropIdentifier
# Handle potential import issues with LLM analyzer
try:
    from llm_enhanced_analyzer import EnhancedLLMAnalyzer
    LLM_ANALYZER_AVAILABLE = True
except (ImportError, KeyboardInterrupt) as e:
    print(f"⚠️  LLM Enhanced Analyzer not available: {e}")
    LLM_ANALYZER_AVAILABLE = False
    # Create a fallback class
    class EnhancedLLMAnalyzer:
        def __init__(self):
            pass
        def get_enhanced_analysis(self, disease_class, confidence, image_path=None):
            return {
                "recovery_suggestions": ["LLM analysis not available - using standard recommendations"],
                "prevention_methods": ["LLM analysis not available - using standard recommendations"]
            }

from prevention_strategies import PreventionStrategiesManager
# Import OpenAI instead of Gemini
from openai_integration import OpenAICottonAnalyzer

class CottonDiseaseAnalyzer:
    """
    Cotton Disease Analyzer enhanced with OpenAI GPT integration
    Combines CNN classification with advanced LLM-based detailed analysis
    """
    
    def __init__(self):
        """Initialize the analyzer with disease information, model components, and OpenAI GPT"""
        # Disease information database
        self.disease_info = {
            "bacterial_blight": {
                "name": "Bacterial Blight",
                "description": "Bacterial blight is a serious disease caused by the bacterium Xanthomonas citri pv. malvacearum. It appears as water-soaked lesions on leaves that eventually turn brown and necrotic.",
                "symptoms": [
                    "Water-soaked spots on leaves",
                    "Angular lesions",
                    "Yellow halos around spots",
                    "Leaf wilting and dropping"
                ],
                "recovery": [
                    "Remove and destroy infected plant parts immediately",
                    "Apply copper-based bactericides as preventive measure",
                    "Ensure proper spacing between plants for air circulation",
                    "Avoid overhead irrigation",
                    "Rotate crops with non-host plants"
                ],
                "prevention": [
                    "Use disease-free seeds",
                    "Practice crop rotation",
                    "Maintain field sanitation",
                    "Apply preventive copper sprays"
                ]
            },
            "curl_virus": {
                "name": "Cotton Leaf Curl Virus",
                "description": "Cotton leaf curl virus is a geminivirus transmitted by whiteflies. It causes leaves to curl upward and become thickened with a crinkled appearance.",
                "symptoms": [
                    "Upward leaf curling",
                    "Leaf thickening",
                    "Crinkled appearance",
                    "Stunted growth",
                    "Reduced boll formation"
                ],
                "recovery": [
                    "Control whitefly populations with insecticides",
                    "Remove and destroy infected plants",
                    "Plant resistant varieties when available",
                    "Use reflective mulches to repel whiteflies",
                    "Maintain field hygiene"
                ],
                "prevention": [
                    "Plant virus-resistant varieties",
                    "Control whitefly vectors",
                    "Use certified seeds",
                    "Maintain field sanitation"
                ]
            },
            "fussarium_wilt": {
                "name": "Fusarium Wilt",
                "description": "Fusarium wilt is a soil-borne fungal disease caused by Fusarium oxysporum f. sp. vasinfectum. It causes yellowing and wilting of leaves, often starting on one side of the plant.",
                "symptoms": [
                    "Yellowing and wilting of leaves",
                    "Vascular discoloration",
                    "Stunted growth",
                    "One-sided symptom development"
                ],
                "recovery": [
                    "Remove and destroy infected plants",
                    "Improve soil drainage",
                    "Apply beneficial fungi like Trichoderma",
                    "Use soil fumigants in severe cases",
                    "Plant resistant varieties"
                ],
                "prevention": [
                    "Plant resistant varieties",
                    "Practice crop rotation",
                    "Maintain soil health",
                    "Avoid planting in infested fields"
                ]
            },
            "healthy": {
                "name": "Healthy Plant",
                "description": "This cotton plant shows no visible signs of disease and is in good health.",
                "symptoms": [
                    "Normal green coloration",
                    "No spots or lesions",
                    "Healthy growth pattern",
                    "No wilting or curling"
                ],
                "recovery": [
                    "Continue with regular care practices including proper watering",
                    "Fertilization",
                    "Pest monitoring"
                ],
                "prevention": [
                    "Maintain good agricultural practices",
                    "Proper irrigation",
                    "Regular monitoring for early disease detection"
                ]
            }
        }
        
        # Initialize model components (in a full implementation, these would be your actual trained models)
        self.cnn_model = self._initialize_cnn_model()
        self.yolo_model = self._initialize_yolo_model()
        
        # Initialize enhanced components with OpenAI integration
        self.dataset_expander = DatasetExpander()
        self.fertilizer_recommender = FertilizerRecommender()
        self.crop_identifier = CropIdentifier()
        
        # Handle LLM analyzer availability
        if LLM_ANALYZER_AVAILABLE:
            self.llm_analyzer = EnhancedLLMAnalyzer()
        else:
            self.llm_analyzer = EnhancedLLMAnalyzer()  # Use fallback
            print("⚠️  Using fallback LLM analyzer - enhanced features may be limited")
            
        self.prevention_manager = PreventionStrategiesManager()
        
        # Initialize OpenAI analyzer if API key is available
        try:
            if os.getenv('OPENAI_API_KEY'):
                self.openai_analyzer = OpenAICottonAnalyzer()
                self.use_openai = True
                print("✅ OpenAI GPT integrated successfully - Enhanced analysis available")
            else:
                self.openai_analyzer = None
                self.use_openai = False
                print("ℹ️  OpenAI GPT not available - Using fallback analysis (set OPENAI_API_KEY for enhanced features)")
        except Exception as e:
            self.openai_analyzer = None
            self.use_openai = False
            print(f"⚠️  OpenAI initialization failed: {e}")
        
        # Image transformation for CNN
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])
        
        print("Cotton Disease Analyzer with OpenAI GPT initialized successfully!")
    
    def _initialize_cnn_model(self):
        """Initialize CNN model (placeholder for your actual model)"""
        # In a real implementation, you would load your trained CNN model:
        # model = torch.load('path/to/your/cnn_model.pth')
        # model.eval()
        # return model
        
        # For demonstration, we'll use a simple placeholder
        print("Initializing CNN model placeholder...")
        return "CNN Model Placeholder"
    
    def _initialize_yolo_model(self):
        """Initialize YOLO model (placeholder for your actual model)"""
        # In a real implementation, you would load your trained YOLO model:
        # model = YOLO('path/to/your/yolo_model.pt')
        # return model
        
        # For demonstration, we'll use a simple placeholder
        print("Initializing YOLO model placeholder...")
        return "YOLO Model Placeholder"
    
    def preprocess_image(self, image_path):
        """
        Preprocess image for CNN analysis with shadow removal
        """
        # Apply shadow removal preprocessing
        enhanced_path = preprocess_image_for_analysis(image_path)
        
        # Load and transform image
        image = Image.open(enhanced_path).convert('RGB')
        return self.transform(image).unsqueeze(0), enhanced_path  # Add batch dimension
    
    def cnn_classify(self, image_tensor):
        """
        Classify image using CNN model
        """
        # In a real implementation, you would use your actual CNN model:
        # with torch.no_grad():
        #     outputs = self.cnn_model(image_tensor)
        #     _, predicted = torch.max(outputs, 1)
        #     confidence = torch.nn.functional.softmax(outputs, dim=1).max().item()
        
        # For demonstration, we'll simulate a prediction
        classes = ['bacterial_blight', 'curl_virus', 'fussarium_wilt', 'healthy']
        predicted_class = random.choice(classes)
        confidence = random.uniform(0.85, 0.99)
        
        return predicted_class, confidence
    
    def yolo_detect(self, image_path):
        """
        Detect objects using YOLO model
        """
        # In a real implementation, you would use your actual YOLO model:
        # results = self.yolo_model(image_path)
        # return results
        
        # For demonstration, we'll simulate detection results
        return {
            "boxes": [(50, 50, 200, 200)],
            "confidences": [0.95],
            "class_ids": [0]
        }
    
    def get_detailed_analysis(self, disease_class, confidence, image_path=None):
        """
        Get detailed analysis from OpenAI GPT or LLM-based system
        """
        # If OpenAI is available and we have an image, use comprehensive OpenAI analysis
        if self.use_openai and image_path and os.path.exists(image_path):
            return self._get_openai_comprehensive_analysis(disease_class, confidence, image_path)
        else:
            return self._get_fallback_analysis(disease_class, confidence, image_path)
    
    def _get_openai_comprehensive_analysis(self, disease_class, confidence, image_path):
        """
        Get comprehensive analysis using OpenAI GPT
        
        Args:
            disease_class (str): Predicted disease class
            confidence (float): Prediction confidence
            image_path (str): Path to the analyzed image
            
        Returns:
            dict: Comprehensive analysis with OpenAI insights
        """
        try:
            # Get comprehensive OpenAI report
            openai_report = self.openai_analyzer.get_comprehensive_report(
                image_path, 
                farmer_info={"prediction": {"disease": disease_class, "confidence": confidence}}
            )
            
            # Get crop identification with image
            crop_info = self.crop_identifier.identify_crop(image_path=image_path)
            
            # Get fertilizer recommendations with OpenAI analysis
            fertilizer_info = self.fertilizer_recommender.get_recommendation(
                disease_class, 
                disease_analysis=openai_report.get("image_analysis"),
                image_path=image_path
            )
            
            # Get prevention strategies
            prevention_strategies = self.prevention_manager.get_prevention_strategies(
                disease_class,
                disease_analysis=openai_report.get("image_analysis")
            )
            
            # Get integrated management plan
            management_plan = self.prevention_manager.get_integrated_management_plan(
                openai_report.get("image_analysis", {}),
                fertilizer_info,
                crop_info
            )
            
            # Compile comprehensive result
            result = {
                "analysis_type": "OpenAI GPT Enhanced",
                "openai_report": openai_report,
                "disease_identification": openai_report.get("image_analysis", {}).get("disease_identification", {}),
                "visual_assessment": openai_report.get("image_analysis", {}).get("visual_symptoms", {}),
                "crop_information": crop_info,
                "fertilizer_recommendation": fertilizer_info,
                "prevention_strategies": prevention_strategies,
                "integrated_management": management_plan,
                "executive_summary": openai_report.get("summary", {}),
                "confidence_score": confidence * 100,
                "ai_insights": {
                    "openai_confidence": openai_report.get("image_analysis", {}).get("disease_identification", {}).get("confidence_percentage", 0),
                    "analysis_quality": "High (AI-Powered)",
                    "recommendation_reliability": "Enhanced with AI insights"
                }
            }
            
            return result
            
        except Exception as e:
            print(f"OpenAI comprehensive analysis failed: {e}")
            # Fallback to standard analysis
            fallback_result = self._get_fallback_analysis(disease_class, confidence, image_path)
            fallback_result["openai_error"] = str(e)
            fallback_result["analysis_type"] = "Fallback (OpenAI failed)"
            return fallback_result
    
    def _get_fallback_analysis(self, disease_class, confidence, image_path=None):
        """
        Fallback analysis method using existing components
        
        Args:
            disease_class (str): Predicted disease class
            confidence (float): Prediction confidence
            image_path (str, optional): Path to the analyzed image
            
        Returns:
            dict: Standard analysis results
        """
        # Get information from database
        if disease_class in self.disease_info:
            info = self.disease_info[disease_class]
        else:
            info = self.disease_info["healthy"]
        
        # Get enhanced LLM analysis for recovery and prevention
        enhanced_analysis = self.llm_analyzer.get_enhanced_analysis(
            disease_class, confidence, image_path
        )
        
        # Get fertilizer recommendation
        fertilizer_info = self.fertilizer_recommender.get_recommendation(disease_class)
        
        # Get crop identification
        crop_info = self.crop_identifier.identify_crop(image_path=image_path)
        
        # Get prevention strategies
        prevention_strategies = self.prevention_manager.get_prevention_strategies(disease_class)
        
        return {
            "analysis_type": "Standard Database + LLM",
            "disease_name": info["name"],
            "description": info["description"],
            "symptoms": info["symptoms"],
            "recovery": enhanced_analysis["recovery_suggestions"],
            "prevention": enhanced_analysis["prevention_methods"],
            "fertilizer_recommendation": fertilizer_info,
            "crop_information": crop_info,
            "prevention_strategies": prevention_strategies,
            "confidence_score": confidence * 100
        }
    
    def analyze_image(self, image_path):
        """
        Complete analysis of cotton leaf image with OpenAI GPT enhancement
        """
        try:
            # Step 1: Preprocess image (includes shadow removal)
            image_tensor, enhanced_path = self.preprocess_image(image_path)
            
            # Step 2: CNN Classification (or OpenAI-based if available)
            if self.use_openai:
                # Use OpenAI for primary analysis
                openai_analysis = self.openai_analyzer.analyze_cotton_disease(enhanced_path)
                disease_class = openai_analysis.get("disease_identification", {}).get("primary_disease", "unknown")
                confidence = openai_analysis.get("disease_identification", {}).get("confidence_percentage", 0) / 100
                
                # Also run CNN for comparison (in a real implementation, this would be actual model inference)
                cnn_disease_class, cnn_confidence = self.cnn_classify(image_tensor)
                
                # For demonstration purposes, we'll prioritize OpenAI analysis when it's available
                # and provides a reasonable confidence level (>50%)
                # In a real implementation, you would use more sophisticated logic to compare predictions
                if confidence > 0.5:
                    # Use OpenAI prediction when confidence is reasonable
                    analysis_method = "OpenAI GPT (Primary Analysis)"
                elif cnn_confidence > confidence:
                    # Fallback to CNN if OpenAI confidence is low and CNN is higher
                    disease_class, confidence = cnn_disease_class, cnn_confidence
                    analysis_method = "CNN (Higher Confidence)"
                else:
                    analysis_method = "OpenAI GPT (Higher Confidence)"
            else:
                # Fallback to CNN only
                disease_class, confidence = self.cnn_classify(image_tensor)
                analysis_method = "CNN Only"
            
            # Step 3: YOLO Detection
            detection_results = self.yolo_detect(enhanced_path)
            
            # Step 4: Detailed Analysis with OpenAI enhancement
            detailed_analysis = self.get_detailed_analysis(disease_class, confidence, enhanced_path)
            
            # Step 5: Add to dataset for future training
            stored_path = self.dataset_expander.add_image(
                image_path, disease_class, confidence
            )
            
            # Step 6: Compile comprehensive results
            result = {
                "success": True,
                "analysis_method": analysis_method,
                "predicted_class": disease_class,
                "confidence": round(confidence * 100, 2),
                "detection_boxes": len(detection_results["boxes"]),
                "analysis": detailed_analysis,
                "enhanced_image_path": enhanced_path,
                "stored_dataset_path": stored_path,
                "openai_enabled": self.use_openai,
                "processing_summary": {
                    "image_preprocessing": "Shadow removal applied",
                    "disease_detection": analysis_method,
                    "detailed_analysis": detailed_analysis.get("analysis_type", "Standard"),
                    "recommendations_generated": True
                }
            }
            
            # Add OpenAI-specific insights if available
            if self.use_openai and "openai_report" in detailed_analysis:
                result["ai_insights"] = {
                    "openai_disease_confidence": detailed_analysis["ai_insights"]["openai_confidence"],
                    "visual_symptoms_detected": detailed_analysis.get("visual_assessment", {}),
                    "environmental_factors": detailed_analysis.get("openai_report", {}).get("image_analysis", {}).get("environmental_factors", {}),
                    "management_plan_available": "integrated_management" in detailed_analysis
                }
            
            return result
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "openai_enabled": self.use_openai,
                "fallback_available": True
            }

# For testing purposes
if __name__ == "__main__":
    analyzer = CottonDiseaseAnalyzer()
    
    # Test with a sample image path (you would replace this with an actual image)
    # result = analyzer.analyze_image("path/to/sample/image.jpg")
    # print(json.dumps(result, indent=2))