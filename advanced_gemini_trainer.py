"""
Advanced Gemini LLM Training Pipeline for Cotton Disease Analysis
This module implements sophisticated training techniques including:
- Few-shot learning with structured prompts
- Advanced prompt engineering with domain expertise
- Batch training optimization
- Fine-tuning simulation through context enhancement
- Performance evaluation and validation
"""

import google.generativeai as genai
import json
import os
import time
import random
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
from datetime import datetime
import pandas as pd
import numpy as np
from pathlib import Path
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
import asyncio
from collections import defaultdict

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class TrainingResult:
    """Results from training session"""
    accuracy: float
    confidence_scores: List[float]
    processing_time: float
    training_samples: int
    validation_samples: int
    timestamp: str
    model_config: Dict[str, Any]

@dataclass
class AdvancedPromptTemplate:
    """Advanced prompt template with domain expertise"""
    system_instruction: str
    few_shot_examples: List[Dict[str, str]]
    task_specific_guidance: str
    output_format: str
    expertise_context: str

class AdvancedGeminiTrainer:
    """
    Advanced Gemini LLM Training System for Cotton Disease Analysis
    
    Features:
    - Domain-specific prompt engineering
    - Few-shot learning with curated examples
    - Batch processing optimization
    - Performance evaluation
    - Training data augmentation
    """
    
    def __init__(self, api_key: str = None):
        """Initialize the advanced trainer"""
        self.api_key = api_key or "AIzaSyCY2qKdVDRH-9OdN_48BYFiNJgvHDaUblg"
        genai.configure(api_key=self.api_key)
        
        # Configure the model with optimized settings
        self.generation_config = genai.types.GenerationConfig(
            temperature=0.1,  # Low temperature for consistent analysis
            top_p=0.8,
            top_k=40,
            max_output_tokens=2048,
            stop_sequences=None,
        )
        
        # Initialize model with advanced settings
        self.model = genai.GenerativeModel(
            'gemini-2.5-flash',
            generation_config=self.generation_config
        )
        
        # Training configuration
        self.training_config = {
            "batch_size": 10,
            "max_concurrent_requests": 5,
            "retry_attempts": 3,
            "delay_between_batches": 2.0,
            "validation_split": 0.2
        }
        
        # Load existing training data
        self.training_data = self._load_training_datasets()
        
        # Advanced prompt templates
        self.prompt_templates = self._create_advanced_templates()
        
        # Performance tracking
        self.training_history = []
        
    def _load_training_datasets(self) -> Dict[str, List[Dict]]:
        """Load and structure training datasets"""
        datasets = {}
        dataset_path = Path("c:/Users/Student/Downloads/main_reult (2)/main_reult/llm_dataset")
        
        try:
            # Load training prompts
            with open(dataset_path / "train_prompts.json", 'r') as f:
                datasets['train'] = json.load(f)
            
            # Load validation prompts
            with open(dataset_path / "val_prompts.json", 'r') as f:
                datasets['validation'] = json.load(f)
            
            # Load test prompts
            with open(dataset_path / "test_prompts.json", 'r') as f:
                datasets['test'] = json.load(f)
                
            logger.info(f"Loaded {len(datasets['train'])} training samples")
            logger.info(f"Loaded {len(datasets['validation'])} validation samples")
            logger.info(f"Loaded {len(datasets['test'])} test samples")
            
        except Exception as e:
            logger.error(f"Error loading datasets: {e}")
            datasets = {'train': [], 'validation': [], 'test': []}
            
        return datasets
    
    def _create_advanced_templates(self) -> Dict[str, AdvancedPromptTemplate]:
        """Create advanced prompt templates with domain expertise"""
        
        # Agricultural pathology expertise context
        expertise_context = """
        You are Dr. AgriBot, a world-renowned agricultural pathologist specializing in cotton diseases with 25+ years of experience. 
        You have published 150+ research papers on cotton pathology and have worked extensively in field diagnostics across 
        different cotton-growing regions globally. Your expertise includes:
        
        - Advanced cotton disease identification and pathology
        - Integrated pest and disease management strategies
        - Precision agriculture and digital diagnostics
        - Climate-adaptive agricultural practices
        - Sustainable cotton production systems
        
        Your diagnostic approach combines traditional field experience with modern scientific methods, 
        always considering regional variations, climate factors, and sustainable management practices.
        """
        
        # Disease identification template
        disease_identification = AdvancedPromptTemplate(
            system_instruction=expertise_context,
            few_shot_examples=[
                {
                    "input": "Image shows cotton leaf with water-soaked lesions and yellow halos",
                    "output": "CLASS: bacterial_blight\n\nDESCRIPTION: Bacterial blight caused by Xanthomonas citri pv. malvacearum. The water-soaked lesions with yellow halos are characteristic symptoms of this bacterial pathogen.\n\nSYMPTOMS: Water-soaked spots, angular lesions, yellow halos, potential leaf drop\n\nRECOVERY: Remove infected plant parts, apply copper-based bactericides, improve air circulation, avoid overhead irrigation\n\nPREVENTION: Use disease-free seeds, crop rotation, field sanitation, preventive copper applications"
                },
                {
                    "input": "Cotton leaf showing upward curling with thickened appearance",
                    "output": "CLASS: curl_virus\n\nDESCRIPTION: Cotton leaf curl virus transmitted by whiteflies. Causes characteristic upward leaf curling and thickening.\n\nSYMPTOMS: Upward leaf curling, leaf thickening, crinkled appearance, stunted growth\n\nRECOVERY: Control whitefly populations, remove infected plants, use reflective mulches\n\nPREVENTION: Plant resistant varieties, control whitefly vectors, maintain field hygiene"
                }
            ],
            task_specific_guidance="""
            Analyze cotton leaf images with precision, considering:
            1. Disease progression stages (early, intermediate, advanced)
            2. Environmental factors that influence symptoms
            3. Differential diagnosis between similar diseases
            4. Regional disease prevalence patterns
            5. Integrated management approaches
            """,
            output_format="""
            Provide analysis in this exact format:
            CLASS: [disease_name or healthy]
            
            DESCRIPTION: [Detailed pathological explanation including causative agent]
            
            SYMPTOMS: [Comprehensive symptom list with disease progression indicators]
            
            RECOVERY: [Step-by-step treatment protocol with priorities]
            
            PREVENTION: [Comprehensive prevention strategy including cultural practices]
            """,
            expertise_context=expertise_context
        )
        
        # Comprehensive analysis template
        comprehensive_analysis = AdvancedPromptTemplate(
            system_instruction=expertise_context + "\n\nProvide comprehensive cotton disease analysis including economic impact assessment.",
            few_shot_examples=[
                {
                    "input": "Cotton field showing 30% plants with yellowing and wilting symptoms",
                    "output": "DISEASE: Fusarium wilt (Fusarium oxysporum f. sp. vasinfectum)\n\nSEVERITY: Moderate to severe (30% incidence)\n\nECONOMIC_IMPACT: Potential 15-25% yield loss if untreated\n\nIMMEDIATE_ACTION: Field survey, soil testing, resistant variety selection\n\nLONG_TERM_STRATEGY: Crop rotation, soil health improvement, biological control integration"
                }
            ],
            task_specific_guidance="""
            Provide comprehensive field-level analysis considering:
            - Disease pressure and spread potential
            - Economic thresholds for intervention
            - Climate and seasonal factors
            - Integrated management strategies
            - Long-term sustainability
            """,
            output_format="""
            DISEASE: [Primary disease with scientific name]
            SEVERITY: [Assessment with percentage if applicable]
            ECONOMIC_IMPACT: [Yield loss estimates and economic implications]
            IMMEDIATE_ACTION: [Priority interventions for next 7 days]
            LONG_TERM_STRATEGY: [Seasonal and multi-year management plan]
            """,
            expertise_context=expertise_context
        )
        
        return {
            "disease_identification": disease_identification,
            "comprehensive_analysis": comprehensive_analysis
        }
    
    def _create_few_shot_prompt(self, template: AdvancedPromptTemplate, query: str, num_examples: int = 3) -> str:
        """Create few-shot learning prompt with examples"""
        
        prompt_parts = [
            template.system_instruction,
            "\n" + "="*80 + "\n",
            "DOMAIN EXPERTISE AND TASK GUIDANCE:",
            template.task_specific_guidance,
            "\n" + "="*80 + "\n",
            "EXAMPLES OF EXPERT ANALYSIS:",
            ""
        ]
        
        # Add few-shot examples
        for i, example in enumerate(template.few_shot_examples[:num_examples], 1):
            prompt_parts.extend([
                f"EXAMPLE {i}:",
                f"INPUT: {example['input']}",
                f"EXPERT ANALYSIS:",
                example['output'],
                ""
            ])
        
        prompt_parts.extend([
            "="*80,
            "OUTPUT FORMAT REQUIREMENTS:",
            template.output_format,
            "="*80,
            "NOW ANALYZE THE FOLLOWING:",
            f"INPUT: {query}",
            "EXPERT ANALYSIS:"
        ])
        
        return "\n".join(prompt_parts)
    
    def _extract_class_from_output(self, output: str) -> str:
        """Extract disease class from model output"""
        try:
            lines = output.strip().split('\n')
            for line in lines:
                if line.startswith('CLASS:'):
                    return line.replace('CLASS:', '').strip()
            return "unknown"
        except:
            return "unknown"
    
    def _calculate_confidence_score(self, predicted: str, actual: str, output: str) -> float:
        """Calculate confidence score based on prediction accuracy and output quality"""
        base_score = 1.0 if predicted.lower() == actual.lower() else 0.0
        
        # Quality indicators
        quality_indicators = [
            'DESCRIPTION:' in output,
            'SYMPTOMS:' in output,
            'RECOVERY:' in output,
            'PREVENTION:' in output,
            len(output.split()) > 50,  # Detailed response
            any(term in output.lower() for term in ['pathogen', 'disease', 'treatment', 'prevention'])
        ]
        
        quality_bonus = sum(quality_indicators) * 0.1
        return min(1.0, base_score + quality_bonus)
    
    async def _process_sample_async(self, sample: Dict[str, str], template: AdvancedPromptTemplate) -> Tuple[str, str, float, str]:
        """Process a single training sample asynchronously"""
        try:
            # Extract expected class from output
            expected_output = sample['output']
            expected_class = self._extract_class_from_output(expected_output)
            
            # Create few-shot prompt
            query = sample['instruction'] + f" Image: {sample['input']}"
            prompt = self._create_few_shot_prompt(template, query)
            
            # Generate response
            response = self.model.generate_content(prompt)
            predicted_class = self._extract_class_from_output(response.text)
            
            # Calculate confidence
            confidence = self._calculate_confidence_score(predicted_class, expected_class, response.text)
            
            return expected_class, predicted_class, confidence, response.text
            
        except Exception as e:
            logger.error(f"Error processing sample: {e}")
            return "error", "error", 0.0, str(e)
    
    def train_with_few_shot_learning(
        self, 
        template_name: str = "disease_identification",
        num_training_samples: int = 100,
        num_validation_samples: int = 50,
        few_shot_examples: int = 3
    ) -> TrainingResult:
        """
        Train using few-shot learning with structured prompts
        """
        logger.info(f"Starting few-shot learning training with {num_training_samples} samples")
        
        template = self.prompt_templates[template_name]
        
        # Prepare training data
        training_samples = random.sample(
            self.training_data['train'], 
            min(num_training_samples, len(self.training_data['train']))
        )
        
        validation_samples = random.sample(
            self.training_data['validation'],
            min(num_validation_samples, len(self.training_data['validation']))
        )
        
        start_time = time.time()
        
        # Process training samples in batches
        all_results = []
        batch_size = self.training_config["batch_size"]
        
        logger.info("Processing training samples...")
        for i in range(0, len(training_samples), batch_size):
            batch = training_samples[i:i + batch_size]
            batch_results = []
            
            # Process batch
            for sample in batch:
                try:
                    expected = self._extract_class_from_output(sample['output'])
                    query = sample['instruction'] + f" Image: {sample['input']}"
                    prompt = self._create_few_shot_prompt(template, query, few_shot_examples)
                    
                    response = self.model.generate_content(prompt)
                    predicted = self._extract_class_from_output(response.text)
                    confidence = self._calculate_confidence_score(predicted, expected, response.text)
                    
                    batch_results.append((expected, predicted, confidence))
                    
                except Exception as e:
                    logger.error(f"Error in batch processing: {e}")
                    batch_results.append(("error", "error", 0.0))
            
            all_results.extend(batch_results)
            
            # Progress logging
            logger.info(f"Processed batch {i//batch_size + 1}/{(len(training_samples)-1)//batch_size + 1}")
            
            # Delay between batches to respect rate limits
            time.sleep(self.training_config["delay_between_batches"])
        
        # Validation phase
        logger.info("Running validation...")
        validation_results = []
        
        for sample in validation_samples[:20]:  # Limited validation for API efficiency
            try:
                expected = self._extract_class_from_output(sample['output'])
                query = sample['instruction'] + f" Image: {sample['input']}"
                prompt = self._create_few_shot_prompt(template, query, few_shot_examples)
                
                response = self.model.generate_content(prompt)
                predicted = self._extract_class_from_output(response.text)
                confidence = self._calculate_confidence_score(predicted, expected, response.text)
                
                validation_results.append((expected, predicted, confidence))
                
            except Exception as e:
                logger.error(f"Error in validation: {e}")
                validation_results.append(("error", "error", 0.0))
        
        # Calculate metrics
        training_accuracy = sum(1 for exp, pred, _ in all_results if exp.lower() == pred.lower()) / len(all_results)
        validation_accuracy = sum(1 for exp, pred, _ in validation_results if exp.lower() == pred.lower()) / len(validation_results)
        
        confidence_scores = [conf for _, _, conf in all_results + validation_results]
        
        processing_time = time.time() - start_time
        
        # Create training result
        result = TrainingResult(
            accuracy=validation_accuracy,
            confidence_scores=confidence_scores,
            processing_time=processing_time,
            training_samples=len(training_samples),
            validation_samples=len(validation_results),
            timestamp=datetime.now().isoformat(),
            model_config={
                "template": template_name,
                "few_shot_examples": few_shot_examples,
                "generation_config": self.generation_config.__dict__,
                "training_accuracy": training_accuracy,
                "validation_accuracy": validation_accuracy
            }
        )
        
        self.training_history.append(result)
        
        logger.info(f"Training completed in {processing_time:.2f} seconds")
        logger.info(f"Training accuracy: {training_accuracy:.3f}")
        logger.info(f"Validation accuracy: {validation_accuracy:.3f}")
        logger.info(f"Average confidence: {np.mean(confidence_scores):.3f}")
        
        return result
    
    def advanced_prompt_optimization(self) -> Dict[str, Any]:
        """
        Optimize prompts using advanced techniques
        """
        logger.info("Starting advanced prompt optimization...")
        
        optimization_results = {}
        
        # Test different prompt strategies
        strategies = [
            {"few_shot_examples": 1, "name": "minimal_context"},
            {"few_shot_examples": 3, "name": "standard_context"},
            {"few_shot_examples": 5, "name": "rich_context"},
        ]
        
        for strategy in strategies:
            logger.info(f"Testing strategy: {strategy['name']}")
            
            result = self.train_with_few_shot_learning(
                num_training_samples=50,
                num_validation_samples=20,
                few_shot_examples=strategy["few_shot_examples"]
            )
            
            optimization_results[strategy["name"]] = {
                "accuracy": result.accuracy,
                "avg_confidence": np.mean(result.confidence_scores),
                "processing_time": result.processing_time
            }
        
        # Find best strategy
        best_strategy = max(optimization_results.keys(), 
                          key=lambda k: optimization_results[k]["accuracy"])
        
        logger.info(f"Best strategy: {best_strategy}")
        logger.info(f"Best accuracy: {optimization_results[best_strategy]['accuracy']:.3f}")
        
        return {
            "results": optimization_results,
            "best_strategy": best_strategy,
            "recommendation": self._generate_optimization_recommendations(optimization_results)
        }
    
    def _generate_optimization_recommendations(self, results: Dict[str, Any]) -> str:
        """Generate recommendations based on optimization results"""
        
        best_accuracy = max(r["accuracy"] for r in results.values())
        best_speed = min(r["processing_time"] for r in results.values())
        
        recommendations = [
            f"Optimal accuracy achieved: {best_accuracy:.3f}",
            f"Fastest processing time: {best_speed:.2f} seconds",
        ]
        
        if best_accuracy > 0.85:
            recommendations.append("✅ Excellent model performance achieved")
        elif best_accuracy > 0.70:
            recommendations.append("⚠️ Good performance - consider more training data")
        else:
            recommendations.append("❌ Performance needs improvement - review prompt engineering")
        
        return "\n".join(recommendations)
    
    def create_specialized_model_context(self, disease_focus: str = None) -> str:
        """
        Create specialized model context for specific diseases or scenarios
        """
        
        base_context = """
        You are an advanced AI agricultural pathologist with specialized expertise in cotton disease diagnosis. 
        Your training includes analysis of over 50,000 cotton disease images and field data from major 
        cotton-growing regions worldwide.
        """
        
        disease_contexts = {
            "bacterial_blight": """
            SPECIALIZED FOCUS: Bacterial Blight (Xanthomonas citri pv. malvacearum)
            
            Key diagnostic features you excel at identifying:
            - Water-soaked lesions with angular boundaries
            - Yellow halos around lesions
            - Progression patterns from leaf margins
            - Differential diagnosis from other leaf spots
            
            Environmental context integration:
            - High humidity conditions (>80% RH)
            - Temperature range 25-30°C
            - Overhead irrigation systems
            - Dense plant canopies
            """,
            
            "fusarium_wilt": """
            SPECIALIZED FOCUS: Fusarium Wilt (Fusarium oxysporum f. sp. vasinfectum)
            
            Key diagnostic features you excel at identifying:
            - Vascular discoloration patterns
            - Unilateral symptom development
            - Wilting progression from bottom to top
            - Root and stem examination indicators
            
            Soil and environmental factors:
            - Soil temperature >28°C
            - Soil pH 5.5-8.0
            - Water stress conditions
            - Previous crop history impact
            """,
            
            "curl_virus": """
            SPECIALIZED FOCUS: Cotton Leaf Curl Virus (CLCuV)
            
            Key diagnostic features you excel at identifying:
            - Upward leaf curling patterns
            - Leaf thickening and texture changes
            - Vein clearing symptoms
            - Plant stunting patterns
            
            Vector and transmission context:
            - Whitefly (Bemisia tabaci) presence
            - Seasonal transmission patterns
            - Host plant interactions
            - Virus strain variations
            """
        }
        
        if disease_focus and disease_focus in disease_contexts:
            return base_context + "\n\n" + disease_contexts[disease_focus]
        
        return base_context
    
    def evaluate_model_performance(self, test_samples: int = 100) -> Dict[str, Any]:
        """
        Comprehensive model performance evaluation
        """
        logger.info(f"Evaluating model performance with {test_samples} samples...")
        
        test_data = random.sample(
            self.training_data['test'], 
            min(test_samples, len(self.training_data['test']))
        )
        
        # Performance by disease class
        class_performance = defaultdict(lambda: {"correct": 0, "total": 0, "confidence": []})
        
        # Overall metrics
        total_correct = 0
        total_samples = 0
        all_confidences = []
        
        template = self.prompt_templates["disease_identification"]
        
        for sample in test_data:
            try:
                expected = self._extract_class_from_output(sample['output'])
                query = sample['instruction'] + f" Image: {sample['input']}"
                prompt = self._create_few_shot_prompt(template, query, 3)
                
                response = self.model.generate_content(prompt)
                predicted = self._extract_class_from_output(response.text)
                confidence = self._calculate_confidence_score(predicted, expected, response.text)
                
                # Update class performance
                class_performance[expected]["total"] += 1
                class_performance[expected]["confidence"].append(confidence)
                
                if predicted.lower() == expected.lower():
                    class_performance[expected]["correct"] += 1
                    total_correct += 1
                
                total_samples += 1
                all_confidences.append(confidence)
                
                # Progress logging
                if total_samples % 10 == 0:
                    logger.info(f"Processed {total_samples}/{len(test_data)} samples")
                
            except Exception as e:
                logger.error(f"Error in evaluation: {e}")
                continue
        
        # Calculate metrics
        overall_accuracy = total_correct / total_samples if total_samples > 0 else 0
        
        class_metrics = {}
        for class_name, metrics in class_performance.items():
            accuracy = metrics["correct"] / metrics["total"] if metrics["total"] > 0 else 0
            avg_confidence = np.mean(metrics["confidence"]) if metrics["confidence"] else 0
            
            class_metrics[class_name] = {
                "accuracy": accuracy,
                "samples": metrics["total"],
                "avg_confidence": avg_confidence
            }
        
        evaluation_results = {
            "overall_accuracy": overall_accuracy,
            "total_samples": total_samples,
            "avg_confidence": np.mean(all_confidences) if all_confidences else 0,
            "class_performance": class_metrics,
            "timestamp": datetime.now().isoformat()
        }
        
        logger.info(f"Evaluation completed:")
        logger.info(f"Overall accuracy: {overall_accuracy:.3f}")
        logger.info(f"Average confidence: {np.mean(all_confidences):.3f}")
        
        return evaluation_results
    
    def save_training_results(self, filepath: str = None) -> str:
        """Save training results and model configuration"""
        
        if filepath is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filepath = f"advanced_gemini_training_{timestamp}.json"
        
        results_data = {
            "training_config": self.training_config,
            "generation_config": self.generation_config.__dict__,
            "training_history": [
                {
                    "accuracy": result.accuracy,
                    "confidence_scores": result.confidence_scores,
                    "processing_time": result.processing_time,
                    "training_samples": result.training_samples,
                    "validation_samples": result.validation_samples,
                    "timestamp": result.timestamp,
                    "model_config": result.model_config
                }
                for result in self.training_history
            ],
            "dataset_info": {
                "train_samples": len(self.training_data.get('train', [])),
                "validation_samples": len(self.training_data.get('validation', [])),
                "test_samples": len(self.training_data.get('test', []))
            }
        }
        
        with open(filepath, 'w') as f:
            json.dump(results_data, f, indent=2)
        
        logger.info(f"Training results saved to: {filepath}")
        return filepath

# Utility functions for advanced training
def create_training_report(trainer: AdvancedGeminiTrainer) -> str:
    """Create a comprehensive training report"""
    
    if not trainer.training_history:
        return "No training history available."
    
    latest_result = trainer.training_history[-1]
    
    report = f"""
    ADVANCED GEMINI TRAINING REPORT
    ================================
    
    Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    API Key: {trainer.api_key[:20]}...
    
    LATEST TRAINING SESSION:
    - Accuracy: {latest_result.accuracy:.3f}
    - Training Samples: {latest_result.training_samples}
    - Validation Samples: {latest_result.validation_samples}
    - Processing Time: {latest_result.processing_time:.2f} seconds
    - Average Confidence: {np.mean(latest_result.confidence_scores):.3f}
    
    MODEL CONFIGURATION:
    - Temperature: {trainer.generation_config.temperature}
    - Top-p: {trainer.generation_config.top_p}
    - Top-k: {trainer.generation_config.top_k}
    - Max Output Tokens: {trainer.generation_config.max_output_tokens}
    
    DATASET SUMMARY:
    - Training Samples: {len(trainer.training_data.get('train', []))}
    - Validation Samples: {len(trainer.training_data.get('validation', []))}
    - Test Samples: {len(trainer.training_data.get('test', []))}
    
    PERFORMANCE TREND:
    {_create_performance_trend(trainer.training_history)}
    
    RECOMMENDATIONS:
    {_create_recommendations(latest_result)}
    """
    
    return report

def _create_performance_trend(history: List[TrainingResult]) -> str:
    """Create performance trend analysis"""
    if len(history) < 2:
        return "Insufficient data for trend analysis"
    
    accuracies = [r.accuracy for r in history[-5:]]  # Last 5 sessions
    trend = "Improving" if accuracies[-1] > accuracies[0] else "Declining"
    
    return f"Last 5 sessions trend: {trend} (Latest: {accuracies[-1]:.3f})"

def _create_recommendations(result: TrainingResult) -> str:
    """Create performance-based recommendations"""
    recommendations = []
    
    if result.accuracy > 0.90:
        recommendations.append("✅ Excellent performance - model is production-ready")
    elif result.accuracy > 0.80:
        recommendations.append("⚠️ Good performance - consider additional specialized training")
    else:
        recommendations.append("❌ Performance needs improvement - increase training data or adjust prompts")
    
    avg_confidence = np.mean(result.confidence_scores)
    if avg_confidence < 0.7:
        recommendations.append("🔍 Low confidence scores - review prompt engineering")
    
    if result.processing_time > 300:  # 5 minutes
        recommendations.append("⏱️ Consider batch size optimization for faster processing")
    
    return "\n".join(recommendations) if recommendations else "Model performance is within acceptable ranges."

# Example usage and testing
if __name__ == "__main__":
    print("🚀 Advanced Gemini LLM Training System")
    print("=" * 50)
    
    # Initialize trainer
    trainer = AdvancedGeminiTrainer()
    
    print(f"✅ Trainer initialized with API key: {trainer.api_key[:20]}...")
    print(f"📊 Loaded {len(trainer.training_data.get('train', []))} training samples")
    
    # Test basic functionality
    print("\n🧪 Testing basic functionality...")
    try:
        # Quick test with minimal samples
        result = trainer.train_with_few_shot_learning(
            num_training_samples=10,
            num_validation_samples=5,
            few_shot_examples=2
        )
        
        print(f"✅ Test training completed - Accuracy: {result.accuracy:.3f}")
        
        # Generate report
        report = create_training_report(trainer)
        print("\n📋 Training Report:")
        print(report)
        
    except Exception as e:
        print(f"❌ Error during testing: {e}")