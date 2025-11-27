"""
Advanced Few-Shot Learning System for Cotton Disease Analysis
This module implements sophisticated few-shot learning techniques specifically
designed for cotton disease identification using the existing dataset.
"""

import json
import random
import numpy as np
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass
from pathlib import Path
import logging
from collections import defaultdict, Counter
import re

logger = logging.getLogger(__name__)

@dataclass
class FewShotExample:
    """Structured few-shot example for cotton disease analysis"""
    image_path: str
    disease_class: str
    symptoms: List[str]
    description: str
    recovery_steps: List[str]
    prevention_methods: List[str]
    confidence_score: float = 1.0

class CottonDiseaseExpertSystem:
    """
    Expert system for cotton disease analysis with advanced few-shot learning
    """
    
    def __init__(self, dataset_path: str = None):
        """Initialize the expert system"""
        self.dataset_path = dataset_path or "c:/Users/Student/Downloads/main_reult (2)/main_reult/llm_dataset"
        self.disease_knowledge = self._load_disease_knowledge()
        self.training_examples = self._load_and_structure_examples()
        self.few_shot_templates = self._create_few_shot_templates()
        
    def _load_disease_knowledge(self) -> Dict[str, Dict]:
        """Load comprehensive disease knowledge base"""
        return {
            "bacterial_blight": {
                "scientific_name": "Xanthomonas citri pv. malvacearum",
                "pathogen_type": "bacteria",
                "key_symptoms": [
                    "water-soaked lesions",
                    "angular spots with yellow halos",
                    "leaf wilting and dropping",
                    "brown necrotic areas"
                ],
                "favorable_conditions": {
                    "temperature": "25-30°C",
                    "humidity": ">80%",
                    "irrigation": "overhead irrigation favors spread"
                },
                "management": {
                    "immediate": [
                        "Remove and destroy infected plant parts",
                        "Apply copper-based bactericides",
                        "Improve air circulation"
                    ],
                    "prevention": [
                        "Use disease-free seeds",
                        "Practice crop rotation",
                        "Maintain field sanitation",
                        "Avoid overhead irrigation"
                    ]
                },
                "economic_impact": "Can cause 10-50% yield loss in severe cases"
            },
            
            "fussarium_wilt": {
                "scientific_name": "Fusarium oxysporum f. sp. vasinfectum",
                "pathogen_type": "fungus",
                "key_symptoms": [
                    "yellowing and wilting of leaves",
                    "vascular discoloration",
                    "stunted growth",
                    "one-sided symptom development"
                ],
                "favorable_conditions": {
                    "temperature": ">28°C soil temperature",
                    "soil_ph": "5.5-8.0",
                    "moisture": "water stress conditions"
                },
                "management": {
                    "immediate": [
                        "Remove and destroy infected plants",
                        "Improve soil drainage",
                        "Apply beneficial fungi like Trichoderma",
                        "Use soil fumigants in severe cases"
                    ],
                    "prevention": [
                        "Plant resistant varieties",
                        "Practice crop rotation",
                        "Maintain soil health",
                        "Avoid planting in infested fields"
                    ]
                },
                "economic_impact": "Highly destructive, can cause complete crop loss"
            },
            
            "curl_virus": {
                "scientific_name": "Cotton leaf curl virus (CLCuV)",
                "pathogen_type": "virus",
                "vector": "Whitefly (Bemisia tabaci)",
                "key_symptoms": [
                    "upward leaf curling",
                    "leaf thickening",
                    "crinkled appearance",
                    "stunted growth",
                    "reduced boll formation"
                ],
                "favorable_conditions": {
                    "temperature": "25-35°C",
                    "vector_presence": "high whitefly populations",
                    "season": "warm growing seasons"
                },
                "management": {
                    "immediate": [
                        "Control whitefly populations with insecticides",
                        "Remove and destroy infected plants",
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
                "economic_impact": "Can reduce yield by 20-80% depending on infection timing"
            },
            
            "healthy": {
                "description": "Healthy cotton plant showing normal growth patterns",
                "characteristics": [
                    "normal green coloration",
                    "no visible lesions or spots",
                    "healthy growth pattern",
                    "no wilting or curling"
                ],
                "maintenance": [
                    "Continue regular care practices",
                    "Proper watering and fertilization",
                    "Regular monitoring for early disease detection",
                    "Maintain good agricultural practices"
                ]
            }
        }
    
    def _load_and_structure_examples(self) -> Dict[str, List[FewShotExample]]:
        """Load and structure training examples by disease class"""
        examples = defaultdict(list)
        
        try:
            # Load training data
            with open(Path(self.dataset_path) / "train_prompts.json", 'r') as f:
                train_data = json.load(f)
            
            for item in train_data:
                # Extract disease class from output
                output = item['output']
                class_match = re.search(r'CLASS:\s*(\w+)', output)
                if not class_match:
                    continue
                
                disease_class = class_match.group(1).lower()
                
                # Extract structured information
                description_match = re.search(r'DESCRIPTION:\s*([^\n]+)', output)
                symptoms_match = re.search(r'SYMPTOMS:\s*([^\n]+)', output)
                recovery_match = re.search(r'RECOVERY:\s*([^\n]+)', output)
                prevention_match = re.search(r'PREVENTION:\s*([^\n]+)', output)
                
                # Create structured example
                example = FewShotExample(
                    image_path=item['input'],
                    disease_class=disease_class,
                    symptoms=symptoms_match.group(1).split(', ') if symptoms_match else [],
                    description=description_match.group(1) if description_match else "",
                    recovery_steps=recovery_match.group(1).split('. ') if recovery_match else [],
                    prevention_methods=prevention_match.group(1).split('. ') if prevention_match else []
                )
                
                examples[disease_class].append(example)
            
            logger.info(f"Loaded examples: {dict([(k, len(v)) for k, v in examples.items()])}")
            
        except Exception as e:
            logger.error(f"Error loading examples: {e}")
        
        return examples
    
    def _create_few_shot_templates(self) -> Dict[str, str]:
        """Create sophisticated few-shot learning templates"""
        
        templates = {
            "expert_diagnosis": """
As Dr. AgriBot, an expert cotton pathologist with 25+ years of experience, analyze this cotton leaf image with the precision of a seasoned field diagnostician.

DIAGNOSTIC METHODOLOGY:
1. Visual symptom assessment with pathological context
2. Disease progression stage evaluation  
3. Environmental factor consideration
4. Differential diagnosis process
5. Evidence-based treatment recommendations

REFERENCE EXAMPLES FROM FIELD EXPERIENCE:

{few_shot_examples}

DIAGNOSTIC FRAMEWORK:
- Symptom Pattern Recognition: Identify characteristic disease signatures
- Pathogen Biology: Consider lifecycle and infection mechanisms  
- Environmental Context: Assess conditions favoring disease development
- Management Strategy: Prioritize interventions by urgency and effectiveness
- Economic Threshold: Consider treatment costs vs. potential losses

Now analyze the following cotton leaf sample:
IMAGE: {query_image}
QUERY: {query_text}

Provide your expert diagnosis following this format:

CLASS: [disease_name or healthy]

EXPERT_ASSESSMENT: [Detailed pathological analysis including causative agent, infection pathway, and disease progression stage]

VISUAL_EVIDENCE: [Specific visual symptoms observed that support the diagnosis, with differential diagnosis considerations]

TREATMENT_PROTOCOL: [Prioritized intervention steps with timeline and success indicators]

PREVENTION_STRATEGY: [Comprehensive prevention plan including cultural practices, resistant varieties, and monitoring protocols]

ECONOMIC_IMPACT: [Yield loss estimates and cost-benefit analysis of treatment options]

CONFIDENCE_LEVEL: [High/Medium/Low with justification based on symptom clarity and diagnostic certainty]
""",

            "rapid_field_assessment": """
You are conducting a rapid field assessment for cotton disease management. Provide quick, actionable insights.

FIELD ASSESSMENT PROTOCOL:

{few_shot_examples}

Current Assessment:
IMAGE: {query_image}
FIELD_CONTEXT: {query_text}

RAPID_DIAGNOSIS:
Disease: [Primary disease identified]
Confidence: [High/Medium/Low]
Urgency: [Immediate/Soon/Monitor]

IMMEDIATE_ACTION_REQUIRED:
- [Priority 1 action within 24 hours]
- [Priority 2 action within 48 hours]
- [Priority 3 action within 1 week]

FIELD_MONITORING:
- [What to watch for in next 7 days]
- [Key indicators of treatment success/failure]
- [When to reassess]
""",

            "integrated_management": """
As an integrated pest management specialist, provide comprehensive cotton disease management recommendations.

IPM FRAMEWORK EXAMPLES:

{few_shot_examples}

Current Situation Analysis:
IMAGE: {query_image}
CONTEXT: {query_text}

INTEGRATED_MANAGEMENT_PLAN:

BIOLOGICAL_CONTROL:
- [Beneficial organisms and biocontrol agents]
- [Soil health enhancement strategies]

CULTURAL_PRACTICES:
- [Crop rotation and variety selection]
- [Planting and irrigation modifications]

CHEMICAL_INTERVENTION:
- [Targeted treatments with resistance management]
- [Application timing and methods]

MONITORING_PROGRAM:
- [Disease threshold establishment]
- [Scouting protocols and record keeping]

SUSTAINABILITY_MEASURES:
- [Long-term soil and ecosystem health]
- [Economic viability assessment]
"""
        }
        
        return templates
    
    def select_optimal_examples(self, disease_class: str, num_examples: int = 3, diversity_factor: float = 0.7) -> List[FewShotExample]:
        """
        Select optimal few-shot examples using diversity and quality metrics
        """
        if disease_class not in self.training_examples:
            # Fallback to random selection from all classes
            all_examples = []
            for examples in self.training_examples.values():
                all_examples.extend(examples)
            return random.sample(all_examples, min(num_examples, len(all_examples)))
        
        candidates = self.training_examples[disease_class]
        
        if len(candidates) <= num_examples:
            return candidates
        
        # Quality scoring based on description length and symptom detail
        for example in candidates:
            quality_score = (
                len(example.description.split()) * 0.3 +
                len(example.symptoms) * 0.4 +
                len(example.recovery_steps) * 0.2 +
                len(example.prevention_methods) * 0.1
            )
            example.confidence_score = min(1.0, quality_score / 20.0)  # Normalize to 0-1
        
        # Select diverse, high-quality examples
        selected = []
        remaining = sorted(candidates, key=lambda x: x.confidence_score, reverse=True)
        
        # First, select highest quality example
        selected.append(remaining.pop(0))
        
        # Then select diverse examples
        for _ in range(num_examples - 1):
            if not remaining:
                break
            
            # Calculate diversity scores
            diversity_scores = []
            for candidate in remaining:
                diversity = self._calculate_diversity(candidate, selected)
                combined_score = diversity * diversity_factor + candidate.confidence_score * (1 - diversity_factor)
                diversity_scores.append((combined_score, candidate))
            
            # Select most diverse, high-quality example
            best_candidate = max(diversity_scores, key=lambda x: x[0])[1]
            selected.append(best_candidate)
            remaining.remove(best_candidate)
        
        return selected
    
    def _calculate_diversity(self, candidate: FewShotExample, selected: List[FewShotExample]) -> float:
        """Calculate diversity score for example selection"""
        if not selected:
            return 1.0
        
        # Calculate symptom overlap
        candidate_symptoms = set(candidate.symptoms)
        
        max_overlap = 0
        for selected_example in selected:
            selected_symptoms = set(selected_example.symptoms)
            overlap = len(candidate_symptoms.intersection(selected_symptoms)) / len(candidate_symptoms.union(selected_symptoms))
            max_overlap = max(max_overlap, overlap)
        
        return 1.0 - max_overlap
    
    def create_few_shot_prompt(self, template_name: str, query_image: str, query_text: str, 
                             target_class: str = None, num_examples: int = 3) -> str:
        """
        Create optimized few-shot learning prompt
        """
        template = self.few_shot_templates.get(template_name, self.few_shot_templates["expert_diagnosis"])
        
        # Select optimal examples
        if target_class:
            examples = self.select_optimal_examples(target_class, num_examples)
        else:
            # Select examples from all classes for general training
            all_examples = []
            for class_name in ["bacterial_blight", "fussarium_wilt", "curl_virus", "healthy"]:
                class_examples = self.select_optimal_examples(class_name, max(1, num_examples // 4))
                all_examples.extend(class_examples)
            examples = all_examples[:num_examples]
        
        # Format examples
        formatted_examples = []
        for i, example in enumerate(examples, 1):
            disease_info = self.disease_knowledge.get(example.disease_class, {})
            
            example_text = f"""
FIELD CASE {i}:
Image: {example.image_path}
Visual Analysis: {example.description}
Key Symptoms: {', '.join(example.symptoms)}
Disease Class: {example.disease_class.upper()}
Scientific Name: {disease_info.get('scientific_name', 'N/A')}
Management Approach: {' '.join(example.recovery_steps)}
Prevention Focus: {' '.join(example.prevention_methods)}
"""
            formatted_examples.append(example_text)
        
        # Create final prompt
        prompt = template.format(
            few_shot_examples='\n'.join(formatted_examples),
            query_image=query_image,
            query_text=query_text
        )
        
        return prompt
    
    def generate_synthetic_examples(self, disease_class: str, num_examples: int = 10) -> List[FewShotExample]:
        """
        Generate synthetic training examples using existing knowledge
        """
        if disease_class not in self.disease_knowledge:
            return []
        
        disease_info = self.disease_knowledge[disease_class]
        synthetic_examples = []
        
        for i in range(num_examples):
            # Create variations of symptoms
            base_symptoms = disease_info.get('key_symptoms', [])
            selected_symptoms = random.sample(base_symptoms, random.randint(2, len(base_symptoms)))
            
            # Generate synthetic description
            description_templates = [
                f"Cotton leaf showing {selected_symptoms[0]} with progression to {selected_symptoms[1] if len(selected_symptoms) > 1 else 'advanced symptoms'}",
                f"Field observation reveals {', '.join(selected_symptoms[:2])} characteristic of {disease_info.get('scientific_name', disease_class)}",
                f"Advanced case displaying {selected_symptoms[-1]} along with {selected_symptoms[0] if len(selected_symptoms) > 1 else 'typical symptoms'}"
            ]
            
            description = random.choice(description_templates)
            
            # Create synthetic example
            synthetic_example = FewShotExample(
                image_path=f"synthetic_{disease_class}_{i}.jpg",
                disease_class=disease_class,
                symptoms=selected_symptoms,
                description=description,
                recovery_steps=disease_info.get('management', {}).get('immediate', []),
                prevention_methods=disease_info.get('management', {}).get('prevention', []),
                confidence_score=0.8  # Lower confidence for synthetic examples
            )
            
            synthetic_examples.append(synthetic_example)
        
        return synthetic_examples
    
    def analyze_dataset_balance(self) -> Dict[str, Any]:
        """Analyze dataset balance and recommend improvements"""
        
        class_distribution = {}
        for class_name, examples in self.training_examples.items():
            class_distribution[class_name] = len(examples)
        
        total_examples = sum(class_distribution.values())
        
        # Calculate balance metrics
        ideal_per_class = total_examples / len(class_distribution)
        imbalance_scores = {}
        
        for class_name, count in class_distribution.items():
            imbalance_scores[class_name] = abs(count - ideal_per_class) / ideal_per_class
        
        # Identify most and least represented classes
        most_represented = max(class_distribution, key=class_distribution.get)
        least_represented = min(class_distribution, key=class_distribution.get)
        
        recommendations = []
        for class_name, imbalance in imbalance_scores.items():
            if imbalance > 0.3:  # 30% deviation from ideal
                if class_distribution[class_name] < ideal_per_class:
                    recommendations.append(f"Increase {class_name} examples by {int(ideal_per_class - class_distribution[class_name])}")
                else:
                    recommendations.append(f"Consider reducing {class_name} examples or augmenting other classes")
        
        return {
            "class_distribution": class_distribution,
            "total_examples": total_examples,
            "ideal_per_class": ideal_per_class,
            "imbalance_scores": imbalance_scores,
            "most_represented": most_represented,
            "least_represented": least_represented,
            "recommendations": recommendations,
            "balance_quality": "Good" if max(imbalance_scores.values()) < 0.2 else "Needs Improvement"
        }

# Advanced training utilities
class PromptEngineering:
    """Advanced prompt engineering utilities"""
    
    @staticmethod
    def create_chain_of_thought_prompt(base_prompt: str, reasoning_steps: List[str]) -> str:
        """Create chain-of-thought reasoning prompt"""
        
        cot_intro = """
Let me think through this step by step:

"""
        
        reasoning_text = ""
        for i, step in enumerate(reasoning_steps, 1):
            reasoning_text += f"Step {i}: {step}\n"
        
        cot_conclusion = """
Based on this systematic analysis, here is my conclusion:

"""
        
        return base_prompt + cot_intro + reasoning_text + cot_conclusion
    
    @staticmethod
    def add_confidence_calibration(prompt: str) -> str:
        """Add confidence calibration to prompts"""
        
        calibration_instruction = """
CONFIDENCE CALIBRATION:
Rate your confidence in this diagnosis on a scale of 1-10, where:
- 1-3: Low confidence (symptoms unclear, multiple possibilities)
- 4-6: Medium confidence (some uncertainty, but likely correct)  
- 7-8: High confidence (clear symptoms, confident diagnosis)
- 9-10: Very high confidence (textbook case, certain diagnosis)

Provide your confidence rating and justify it based on:
- Clarity of visual symptoms
- Consistency with known disease patterns
- Potential for differential diagnosis confusion
- Quality of the input image

"""
        
        return prompt + "\n\n" + calibration_instruction
    
    @staticmethod
    def create_multi_perspective_prompt(base_prompt: str, perspectives: List[str]) -> str:
        """Create multi-perspective analysis prompt"""
        
        multi_perspective_intro = """
Analyze this case from multiple expert perspectives:

"""
        
        perspective_text = ""
        for perspective in perspectives:
            perspective_text += f"From the perspective of a {perspective}:\n[Provide analysis]\n\n"
        
        synthesis = """
INTEGRATED EXPERT CONSENSUS:
Synthesize the above perspectives into a unified diagnosis and recommendation:

"""
        
        return base_prompt + multi_perspective_intro + perspective_text + synthesis

# Testing and validation utilities
def test_few_shot_system():
    """Test the few-shot learning system"""
    
    print("🧪 Testing Few-Shot Learning System")
    print("=" * 50)
    
    # Initialize system
    expert_system = CottonDiseaseExpertSystem()
    
    # Test dataset balance analysis
    balance_analysis = expert_system.analyze_dataset_balance()
    print(f"Dataset Balance: {balance_analysis['balance_quality']}")
    print(f"Class Distribution: {balance_analysis['class_distribution']}")
    
    # Test example selection
    for disease_class in ["bacterial_blight", "fussarium_wilt", "curl_virus"]:
        examples = expert_system.select_optimal_examples(disease_class, 3)
        print(f"\n{disease_class}: Selected {len(examples)} examples")
        
        if examples:
            avg_quality = np.mean([ex.confidence_score for ex in examples])
            print(f"Average quality score: {avg_quality:.3f}")
    
    # Test prompt generation
    test_prompt = expert_system.create_few_shot_prompt(
        "expert_diagnosis",
        "test_image.jpg",
        "Analyze this cotton leaf for disease symptoms",
        "bacterial_blight",
        3
    )
    
    print(f"\n📝 Generated prompt length: {len(test_prompt)} characters")
    print("✅ Few-shot system test completed")

if __name__ == "__main__":
    test_few_shot_system()