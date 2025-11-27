"""
Advanced Prompt Engineering and Training Utilities for Gemini LLM
This module provides sophisticated prompt engineering techniques and training utilities
for optimal cotton disease analysis performance.
"""

import json
import re
import random
from typing import Dict, List, Tuple, Optional, Any, Callable
from dataclasses import dataclass, asdict
from datetime import datetime
import numpy as np
from pathlib import Path
import logging
from enum import Enum
import hashlib

logger = logging.getLogger(__name__)

class PromptType(Enum):
    """Types of prompt engineering techniques"""
    BASIC = "basic"
    FEW_SHOT = "few_shot"
    CHAIN_OF_THOUGHT = "chain_of_thought"
    TREE_OF_THOUGHT = "tree_of_thought"
    ROLE_PLAYING = "role_playing"
    MULTI_PERSPECTIVE = "multi_perspective"
    SELF_CONSISTENCY = "self_consistency"

@dataclass
class PromptTemplate:
    """Advanced prompt template with metadata"""
    name: str
    template_type: PromptType
    system_instruction: str
    user_template: str
    few_shot_examples: List[Dict[str, str]]
    chain_of_thought_steps: List[str]
    role_context: str
    output_format: str
    validation_criteria: List[str]
    performance_metrics: Dict[str, float]
    created_at: str
    version: str

class AdvancedPromptEngineer:
    """
    Advanced prompt engineering system for cotton disease analysis
    """
    
    def __init__(self):
        """Initialize the prompt engineering system"""
        self.templates = {}
        self.performance_history = {}
        self.optimization_rules = self._load_optimization_rules()
        
        # Load existing templates
        self._create_base_templates()
        
    def _load_optimization_rules(self) -> Dict[str, Any]:
        """Load prompt optimization rules and best practices"""
        return {
            "token_limits": {
                "max_prompt_tokens": 4000,
                "ideal_prompt_tokens": 2000,
                "max_output_tokens": 2048
            },
            "structure_rules": {
                "use_clear_delimiters": True,
                "include_examples": True,
                "specify_output_format": True,
                "add_confidence_measures": True
            },
            "content_rules": {
                "domain_specific_terminology": True,
                "progressive_difficulty": True,
                "diverse_examples": True,
                "clear_instructions": True
            },
            "performance_targets": {
                "accuracy_threshold": 0.85,
                "confidence_threshold": 0.80,
                "response_time_threshold": 30.0
            }
        }
    
    def _create_base_templates(self) -> None:
        """Create base prompt templates"""
        
        # Expert Agricultural Pathologist Template
        expert_template = PromptTemplate(
            name="expert_pathologist",
            template_type=PromptType.ROLE_PLAYING,
            system_instruction="""You are Dr. Sarah Chen, a world-renowned agricultural pathologist with 30 years of experience in cotton disease diagnosis. You have:

- PhD in Plant Pathology from Cornell University
- 200+ published research papers on cotton diseases
- Field experience across 25+ countries
- Expertise in integrated disease management
- Recognition as the top cotton disease expert globally

Your diagnostic approach combines:
- Systematic visual analysis using established pathological criteria
- Integration of environmental and historical factors
- Evidence-based treatment recommendations
- Consideration of economic thresholds and sustainability""",
            
            user_template="""Analyze this cotton leaf sample with your expert knowledge:

IMAGE: {image_path}
FIELD_CONTEXT: {field_context}
FARMER_QUERY: {farmer_query}

Apply your systematic diagnostic methodology:

1. VISUAL SYMPTOM ASSESSMENT
2. PATHOGEN IDENTIFICATION  
3. DISEASE PROGRESSION EVALUATION
4. ENVIRONMENTAL FACTOR ANALYSIS
5. DIFFERENTIAL DIAGNOSIS
6. TREATMENT RECOMMENDATION
7. PREVENTION STRATEGY

Provide your expert diagnosis following the specified output format.""",
            
            few_shot_examples=[],
            chain_of_thought_steps=[
                "Examine leaf morphology and color patterns",
                "Identify characteristic lesion types and patterns", 
                "Assess disease progression stage",
                "Consider environmental conditions favoring disease",
                "Rule out similar diseases through differential diagnosis",
                "Determine treatment urgency and approach",
                "Recommend integrated management strategy"
            ],
            
            role_context="Expert agricultural pathologist with extensive field experience",
            
            output_format="""
DISEASE_DIAGNOSIS: [Primary disease with confidence level]
PATHOGEN: [Scientific name and type]
SYMPTOMS_ANALYSIS: [Detailed symptom description with pathological basis]
DISEASE_STAGE: [Early/Intermediate/Advanced with progression indicators]
SEVERITY_ASSESSMENT: [Mild/Moderate/Severe with % affected area estimate]
TREATMENT_PRIORITY: [Immediate/Soon/Monitor with justification]
MANAGEMENT_PROTOCOL:
  - Immediate (0-3 days): [Specific actions]
  - Short-term (1-2 weeks): [Follow-up treatments]  
  - Long-term (season/next season): [Prevention strategies]
ECONOMIC_IMPACT: [Yield loss estimate and treatment cost-benefit]
MONITORING_PLAN: [What to watch for and when to reassess]
CONFIDENCE_LEVEL: [High/Medium/Low with supporting evidence]
""",
            
            validation_criteria=[
                "Disease identification accuracy",
                "Scientific terminology correctness",
                "Treatment recommendation appropriateness",
                "Economic consideration inclusion",
                "Confidence level justification"
            ],
            
            performance_metrics={
                "accuracy": 0.0,
                "avg_confidence": 0.0,
                "response_time": 0.0,
                "user_satisfaction": 0.0
            },
            
            created_at=datetime.now().isoformat(),
            version="1.0"
        )
        
        # Rapid Field Assessment Template
        rapid_template = PromptTemplate(
            name="rapid_field_assessment",
            template_type=PromptType.FEW_SHOT,
            system_instruction="""You are conducting rapid field assessments for cotton disease management. Provide quick, actionable insights for immediate decision-making by farmers and agronomists.""",
            
            user_template="""RAPID FIELD ASSESSMENT

LOCATION: {location}
DATE: {assessment_date}
WEATHER: {weather_conditions}
CROP_STAGE: {crop_stage}
IMAGE: {image_path}

Provide immediate assessment for field management decisions:""",
            
            few_shot_examples=[
                {
                    "input": "Cotton field showing 20% plants with yellowing leaves, hot dry weather, flowering stage",
                    "output": "RAPID_DIAGNOSIS: Fusarium wilt - HIGH PROBABILITY\nURGENCY: IMMEDIATE ACTION REQUIRED\nACTION: Remove infected plants TODAY, test soil, prepare alternative management"
                },
                {
                    "input": "Scattered water-soaked spots on leaves, recent heavy rain, vegetative stage", 
                    "output": "RAPID_DIAGNOSIS: Bacterial blight - LIKELY\nURGENCY: TREAT WITHIN 48 HOURS\nACTION: Apply copper bactericide, improve drainage, monitor spread"
                }
            ],
            
            chain_of_thought_steps=[
                "Quick visual triage - disease vs. non-disease",
                "Pattern recognition for common diseases", 
                "Urgency assessment based on spread potential",
                "Immediate action prioritization"
            ],
            
            role_context="Field consultant providing rapid disease assessment",
            
            output_format="""
RAPID_DIAGNOSIS: [Disease + Confidence Level]
URGENCY: [IMMEDIATE/SOON/MONITOR]
PRIMARY_ACTION: [Most critical action within 24-48 hours]
SECONDARY_ACTIONS: [Follow-up actions within 1 week]
WATCH_FOR: [Key indicators to monitor]
REASSESS_IN: [Timeline for next evaluation]
""",
            
            validation_criteria=[
                "Speed of assessment",
                "Action prioritization accuracy", 
                "Urgency level appropriateness",
                "Practical feasibility of recommendations"
            ],
            
            performance_metrics={
                "accuracy": 0.0,
                "response_time": 0.0,
                "action_success_rate": 0.0
            },
            
            created_at=datetime.now().isoformat(),
            version="1.0"
        )
        
        # Chain-of-Thought Diagnosis Template
        cot_template = PromptTemplate(
            name="chain_of_thought_diagnosis",
            template_type=PromptType.CHAIN_OF_THOUGHT,
            system_instruction="""You are an expert cotton pathologist. Think through your diagnosis step by step, showing your reasoning process clearly.""",
            
            user_template="""Let me analyze this cotton disease case step by step:

IMAGE: {image_path}
CONTEXT: {context}

Let me work through this systematically:""",
            
            few_shot_examples=[],
            
            chain_of_thought_steps=[
                "Step 1: Initial visual observation - What do I see?",
                "Step 2: Symptom categorization - What type of symptoms are these?", 
                "Step 3: Pattern analysis - What patterns indicate specific diseases?",
                "Step 4: Environmental context - What conditions favor this disease?",
                "Step 5: Differential diagnosis - What other diseases could this be?",
                "Step 6: Evidence weighing - What evidence supports my top diagnosis?",
                "Step 7: Confidence assessment - How certain am I?",
                "Step 8: Treatment logic - What treatment approach makes most sense?"
            ],
            
            role_context="Expert pathologist demonstrating diagnostic reasoning",
            
            output_format="""
STEP 1 - INITIAL OBSERVATION:
[What I observe in the image]

STEP 2 - SYMPTOM CATEGORIZATION:
[Type and category of symptoms]

STEP 3 - PATTERN ANALYSIS:
[Disease-specific patterns identified]

STEP 4 - ENVIRONMENTAL CONTEXT:
[Environmental factors considered]

STEP 5 - DIFFERENTIAL DIAGNOSIS:
[Alternative diseases considered and ruled out]

STEP 6 - EVIDENCE WEIGHING:
[Key evidence supporting diagnosis]

STEP 7 - CONFIDENCE ASSESSMENT:
[Confidence level with justification]

STEP 8 - TREATMENT LOGIC:
[Reasoning behind treatment recommendations]

FINAL DIAGNOSIS: [Disease with confidence level]
TREATMENT PLAN: [Evidence-based recommendations]
""",
            
            validation_criteria=[
                "Logical reasoning flow",
                "Evidence-based conclusions",
                "Thorough differential diagnosis",
                "Clear step-by-step thinking"
            ],
            
            performance_metrics={
                "reasoning_quality": 0.0,
                "diagnostic_accuracy": 0.0,
                "transparency_score": 0.0
            },
            
            created_at=datetime.now().isoformat(),
            version="1.0"
        )
        
        # Store templates
        self.templates = {
            "expert_pathologist": expert_template,
            "rapid_field_assessment": rapid_template, 
            "chain_of_thought_diagnosis": cot_template
        }
    
    def optimize_prompt(self, template_name: str, performance_data: Dict[str, float]) -> PromptTemplate:
        """
        Optimize prompt based on performance data
        """
        if template_name not in self.templates:
            raise ValueError(f"Template {template_name} not found")
        
        template = self.templates[template_name]
        optimized_template = self._create_optimized_version(template, performance_data)
        
        # Update template with optimization
        self.templates[f"{template_name}_optimized"] = optimized_template
        
        logger.info(f"Optimized template {template_name} based on performance data")
        return optimized_template
    
    def _create_optimized_version(self, template: PromptTemplate, performance_data: Dict[str, float]) -> PromptTemplate:
        """Create optimized version of template"""
        
        optimizations = []
        
        # Accuracy optimization
        if performance_data.get("accuracy", 0) < self.optimization_rules["performance_targets"]["accuracy_threshold"]:
            optimizations.append("accuracy")
            
        # Confidence optimization  
        if performance_data.get("avg_confidence", 0) < self.optimization_rules["performance_targets"]["confidence_threshold"]:
            optimizations.append("confidence")
            
        # Speed optimization
        if performance_data.get("response_time", 0) > self.optimization_rules["performance_targets"]["response_time_threshold"]:
            optimizations.append("speed")
        
        # Apply optimizations
        optimized_template = self._apply_optimizations(template, optimizations)
        optimized_template.version = f"{template.version}_opt"
        optimized_template.created_at = datetime.now().isoformat()
        
        return optimized_template
    
    def _apply_optimizations(self, template: PromptTemplate, optimizations: List[str]) -> PromptTemplate:
        """Apply specific optimizations to template"""
        
        optimized = PromptTemplate(**asdict(template))
        
        for optimization in optimizations:
            if optimization == "accuracy":
                # Add more specific instructions and examples
                optimized.system_instruction += "\n\nFOCUS ON ACCURACY: Pay special attention to distinguishing features between similar diseases. Use differential diagnosis to rule out alternatives."
                
                # Add validation step
                optimized.user_template += "\n\nVALIDATION CHECK: Double-check your diagnosis against known disease characteristics before providing final answer."
                
            elif optimization == "confidence":
                # Add confidence calibration
                optimized.output_format += "\nCONFIDENCE_CALIBRATION: Rate your confidence 1-10 and explain what additional information would increase certainty."
                
            elif optimization == "speed":
                # Streamline instructions
                optimized.user_template = optimized.user_template.replace("systematically:", "quickly:")
                optimized.chain_of_thought_steps = optimized.chain_of_thought_steps[:5]  # Reduce steps
        
        return optimized
    
    def generate_adaptive_prompt(self, context: Dict[str, Any], difficulty_level: str = "medium") -> str:
        """
        Generate adaptive prompt based on context and difficulty
        """
        
        # Select base template based on context
        if context.get("urgency") == "high":
            base_template = self.templates["rapid_field_assessment"]
        elif context.get("detailed_analysis", False):
            base_template = self.templates["chain_of_thought_diagnosis"]
        else:
            base_template = self.templates["expert_pathologist"]
        
        # Adapt based on difficulty level
        adapted_prompt = self._adapt_for_difficulty(base_template, difficulty_level)
        
        # Inject context
        adapted_prompt = self._inject_context(adapted_prompt, context)
        
        return adapted_prompt
    
    def _adapt_for_difficulty(self, template: PromptTemplate, difficulty: str) -> str:
        """Adapt prompt for different difficulty levels"""
        
        if difficulty == "easy":
            # Simpler language, more guidance
            adaptation = "Focus on the most obvious symptoms. Look for clear, distinctive disease signs."
        elif difficulty == "hard": 
            # More sophisticated analysis required
            adaptation = "This case requires advanced differential diagnosis. Consider subtle symptoms and complex disease interactions."
        else:  # medium
            adaptation = "Apply standard diagnostic procedures with attention to key distinguishing features."
        
        # Create adapted prompt
        adapted = f"{template.system_instruction}\n\nDIFFICULTY ADAPTATION: {adaptation}\n\n{template.user_template}"
        
        return adapted
    
    def _inject_context(self, prompt: str, context: Dict[str, Any]) -> str:
        """Inject contextual information into prompt"""
        
        # Extract context variables
        image_path = context.get("image_path", "cotton_leaf_sample.jpg")
        field_context = context.get("field_context", "Standard field conditions")
        farmer_query = context.get("farmer_query", "Please diagnose this cotton disease")
        location = context.get("location", "Cotton growing region")
        weather_conditions = context.get("weather", "Normal growing conditions")
        crop_stage = context.get("crop_stage", "Vegetative stage")
        assessment_date = context.get("date", datetime.now().strftime("%Y-%m-%d"))
        
        # Format prompt with context
        formatted_prompt = prompt.format(
            image_path=image_path,
            field_context=field_context,
            farmer_query=farmer_query,
            location=location,
            weather_conditions=weather_conditions,
            crop_stage=crop_stage,
            assessment_date=assessment_date,
            context=f"Location: {location}, Weather: {weather_conditions}, Stage: {crop_stage}"
        )
        
        return formatted_prompt
    
    def create_multi_agent_prompt(self, perspectives: List[str]) -> str:
        """
        Create multi-agent consultation prompt
        """
        
        agent_prompts = {
            "plant_pathologist": "As a plant pathologist, focus on disease identification and pathogen biology",
            "field_agronomist": "As a field agronomist, focus on practical management and farmer implementation",
            "crop_consultant": "As a crop consultant, focus on economic impact and cost-effective solutions", 
            "research_scientist": "As a research scientist, focus on latest scientific findings and emerging treatments",
            "extension_specialist": "As an extension specialist, focus on educational aspects and farmer communication"
        }
        
        consultation_prompt = """
MULTI-EXPERT CONSULTATION

You are participating in a multi-expert consultation on this cotton disease case. Each expert will provide their perspective:

"""
        
        for perspective in perspectives:
            if perspective in agent_prompts:
                consultation_prompt += f"\n{perspective.upper()}: {agent_prompts[perspective]}\n"
        
        consultation_prompt += """
After each expert provides their analysis, synthesize the consultation into unified recommendations that incorporate all perspectives.

IMAGE: {image_path}
CASE DETAILS: {case_details}

Begin consultation:
"""
        
        return consultation_prompt
    
    def validate_prompt_quality(self, prompt: str) -> Dict[str, Any]:
        """
        Validate prompt quality against best practices
        """
        
        validation_results = {
            "token_count": len(prompt.split()),
            "structure_score": 0.0,
            "clarity_score": 0.0,
            "completeness_score": 0.0,
            "specificity_score": 0.0,
            "overall_score": 0.0,
            "recommendations": []
        }
        
        # Token count validation
        token_count = validation_results["token_count"]
        if token_count > self.optimization_rules["token_limits"]["max_prompt_tokens"]:
            validation_results["recommendations"].append("Prompt too long - consider reducing length")
        elif token_count < 100:
            validation_results["recommendations"].append("Prompt too short - add more detail")
        
        # Structure validation
        structure_elements = [
            "system instruction" in prompt.lower(),
            "output format" in prompt.lower() or "format:" in prompt.lower(),
            "example" in prompt.lower() or "step" in prompt.lower(),
            len(re.findall(r'\n\n', prompt)) >= 2  # Multiple sections
        ]
        validation_results["structure_score"] = sum(structure_elements) / len(structure_elements)
        
        # Clarity validation
        clarity_elements = [
            len(re.findall(r'[.!?]', prompt)) > 5,  # Sufficient sentences
            "analyze" in prompt.lower() or "identify" in prompt.lower(),  # Clear task
            "{" in prompt and "}" in prompt,  # Template variables
            not bool(re.search(r'[^\x00-\x7F]', prompt))  # ASCII characters only
        ]
        validation_results["clarity_score"] = sum(clarity_elements) / len(clarity_elements)
        
        # Completeness validation
        completeness_elements = [
            "disease" in prompt.lower(),
            "symptoms" in prompt.lower(),
            "treatment" in prompt.lower() or "management" in prompt.lower(),
            "confidence" in prompt.lower()
        ]
        validation_results["completeness_score"] = sum(completeness_elements) / len(completeness_elements)
        
        # Specificity validation
        domain_terms = ["cotton", "patholog", "diagnos", "bacteri", "fusarium", "virus"]
        specificity_count = sum(1 for term in domain_terms if term in prompt.lower())
        validation_results["specificity_score"] = min(1.0, specificity_count / len(domain_terms))
        
        # Overall score
        scores = [
            validation_results["structure_score"],
            validation_results["clarity_score"], 
            validation_results["completeness_score"],
            validation_results["specificity_score"]
        ]
        validation_results["overall_score"] = np.mean(scores)
        
        # Quality recommendations
        if validation_results["overall_score"] < 0.7:
            validation_results["recommendations"].append("Overall prompt quality needs improvement")
        if validation_results["structure_score"] < 0.5:
            validation_results["recommendations"].append("Improve prompt structure with clear sections")
        if validation_results["specificity_score"] < 0.5:
            validation_results["recommendations"].append("Add more domain-specific terminology")
        
        return validation_results
    
    def generate_prompt_variants(self, base_prompt: str, num_variants: int = 5) -> List[str]:
        """
        Generate variants of a prompt for A/B testing
        """
        
        variants = []
        
        # Variant 1: More formal tone
        formal_variant = base_prompt.replace("analyze", "conduct a comprehensive analysis of")
        formal_variant = formal_variant.replace("identify", "systematically identify")
        variants.append(formal_variant)
        
        # Variant 2: More casual tone
        casual_variant = base_prompt.replace("conduct", "take a look at")
        casual_variant = casual_variant.replace("systematic", "careful")
        variants.append(casual_variant)
        
        # Variant 3: More detailed instructions
        detailed_variant = base_prompt + "\n\nPLEASE NOTE: Pay particular attention to lesion patterns, color changes, and distribution of symptoms across the leaf surface."
        variants.append(detailed_variant)
        
        # Variant 4: Shorter, more concise
        concise_variant = re.sub(r'\n\n+', '\n', base_prompt)  # Reduce spacing
        concise_variant = re.sub(r'Please note.*?\n', '', concise_variant)  # Remove extra notes
        variants.append(concise_variant)
        
        # Variant 5: Question-based approach
        question_variant = base_prompt.replace("Analyze", "What do you see when you analyze")
        question_variant = question_variant.replace("Identify", "Can you identify")
        variants.append(question_variant)
        
        return variants[:num_variants]
    
    def save_template_library(self, filepath: str = None) -> str:
        """Save template library to file"""
        
        if filepath is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filepath = f"prompt_template_library_{timestamp}.json"
        
        # Convert templates to serializable format
        serializable_templates = {}
        for name, template in self.templates.items():
            template_dict = asdict(template)
            template_dict["template_type"] = template.template_type.value
            serializable_templates[name] = template_dict
        
        library_data = {
            "templates": serializable_templates,
            "optimization_rules": self.optimization_rules,
            "performance_history": self.performance_history,
            "created_at": datetime.now().isoformat(),
            "version": "1.0"
        }
        
        with open(filepath, 'w') as f:
            json.dump(library_data, f, indent=2)
        
        logger.info(f"Template library saved to: {filepath}")
        return filepath

# Advanced training utilities
class TrainingDataAugmentation:
    """Advanced training data augmentation for prompt engineering"""
    
    @staticmethod
    def augment_examples(examples: List[Dict[str, str]], augmentation_factor: int = 2) -> List[Dict[str, str]]:
        """Augment training examples with variations"""
        
        augmented = []
        
        for example in examples:
            # Original example
            augmented.append(example)
            
            # Create variations
            for i in range(augmentation_factor):
                variant = TrainingDataAugmentation.create_variant(example, i)
                augmented.append(variant)
        
        return augmented
    
    @staticmethod
    def create_variant(example: Dict[str, str], variant_type: int) -> Dict[str, str]:
        """Create variant of training example"""
        
        variant = example.copy()
        
        if variant_type == 0:
            # Paraphrase input
            variant["input"] = TrainingDataAugmentation.paraphrase_text(example["input"])
        elif variant_type == 1:
            # Add context to input
            variant["input"] = f"In field conditions, {example['input']}"
        
        return variant
    
    @staticmethod
    def paraphrase_text(text: str) -> str:
        """Simple paraphrasing for text augmentation"""
        
        paraphrases = {
            "shows": "displays",
            "cotton leaf": "cotton plant leaf",
            "disease": "pathological condition",
            "symptoms": "signs",
            "infected": "affected"
        }
        
        paraphrased = text
        for original, replacement in paraphrases.items():
            paraphrased = paraphrased.replace(original, replacement)
        
        return paraphrased

# Testing utilities
def test_prompt_engineering():
    """Test the prompt engineering system"""
    
    print("🧪 Testing Advanced Prompt Engineering System")
    print("=" * 60)
    
    # Initialize system
    engineer = AdvancedPromptEngineer()
    
    # Test template creation
    print(f"✅ Created {len(engineer.templates)} base templates")
    
    # Test adaptive prompt generation
    context = {
        "image_path": "test_cotton_leaf.jpg",
        "urgency": "medium",
        "field_context": "Mid-season field with irrigation",
        "farmer_query": "Plants showing yellowing, need diagnosis"
    }
    
    adaptive_prompt = engineer.generate_adaptive_prompt(context)
    print(f"📝 Generated adaptive prompt ({len(adaptive_prompt)} chars)")
    
    # Test prompt validation
    validation = engineer.validate_prompt_quality(adaptive_prompt)
    print(f"🔍 Prompt quality score: {validation['overall_score']:.3f}")
    print(f"📊 Structure: {validation['structure_score']:.3f}, Clarity: {validation['clarity_score']:.3f}")
    
    # Test variant generation
    variants = engineer.generate_prompt_variants(adaptive_prompt, 3)
    print(f"🔄 Generated {len(variants)} prompt variants")
    
    # Test template optimization
    performance_data = {"accuracy": 0.75, "avg_confidence": 0.70, "response_time": 45.0}
    optimized = engineer.optimize_prompt("expert_pathologist", performance_data)
    print(f"⚡ Optimized template version: {optimized.version}")
    
    # Save template library
    filepath = engineer.save_template_library()
    print(f"💾 Saved template library to: {filepath}")
    
    print("✅ Prompt engineering system test completed")

if __name__ == "__main__":
    test_prompt_engineering()