"""
Advanced Gemini Training Test Suite
This module provides comprehensive testing and validation for the advanced training system.
"""

import sys
import os
import time
import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Tuple
import numpy as np
from datetime import datetime

# Add project root to path
project_root = Path(__file__).parent
sys.path.append(str(project_root))

# Import our advanced training modules
try:
    from advanced_gemini_trainer import AdvancedGeminiTrainer, TrainingResult, create_training_report
    from advanced_few_shot_learning import CottonDiseaseExpertSystem, FewShotExample
    from advanced_prompt_engineering import AdvancedPromptEngineer, PromptType
    print("✅ Successfully imported advanced training modules")
except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('advanced_training_test.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class AdvancedTrainingTestSuite:
    """
    Comprehensive test suite for advanced Gemini training system
    """
    
    def __init__(self):
        """Initialize test suite"""
        self.test_results = {}
        self.performance_metrics = {}
        self.trainer = None
        self.expert_system = None
        self.prompt_engineer = None
        
        # Test configuration
        self.test_config = {
            "quick_test_samples": 10,
            "full_test_samples": 50,
            "validation_samples": 20,
            "few_shot_examples": 3,
            "timeout_seconds": 300
        }
    
    def setup_test_environment(self) -> bool:
        """Set up test environment and validate configuration"""
        
        print("🔧 Setting up test environment...")
        
        try:
            # Initialize trainer with API key
            self.trainer = AdvancedGeminiTrainer()
            print(f"✅ Trainer initialized with API key: {self.trainer.api_key[:20]}...")
            
            # Initialize expert system
            self.expert_system = CottonDiseaseExpertSystem()
            print(f"✅ Expert system initialized with {len(self.expert_system.training_examples)} disease classes")
            
            # Initialize prompt engineer
            self.prompt_engineer = AdvancedPromptEngineer()
            print(f"✅ Prompt engineer initialized with {len(self.prompt_engineer.templates)} templates")
            
            # Validate dataset availability
            if not self.trainer.training_data['train']:
                print("❌ No training data available")
                return False
            
            print(f"📊 Dataset loaded: {len(self.trainer.training_data['train'])} training samples")
            return True
            
        except Exception as e:
            print(f"❌ Setup failed: {e}")
            logger.error(f"Test environment setup failed: {e}")
            return False
    
    def test_basic_functionality(self) -> Dict[str, Any]:
        """Test basic functionality of all components"""
        
        print("\n🧪 Testing Basic Functionality")
        print("=" * 50)
        
        test_results = {
            "trainer_init": False,
            "expert_system_init": False,
            "prompt_engineer_init": False,
            "api_connection": False,
            "dataset_loading": False
        }
        
        try:
            # Test trainer initialization
            test_results["trainer_init"] = self.trainer is not None
            print(f"{'✅' if test_results['trainer_init'] else '❌'} Trainer initialization")
            
            # Test expert system initialization
            test_results["expert_system_init"] = self.expert_system is not None
            print(f"{'✅' if test_results['expert_system_init'] else '❌'} Expert system initialization")
            
            # Test prompt engineer initialization
            test_results["prompt_engineer_init"] = self.prompt_engineer is not None
            print(f"{'✅' if test_results['prompt_engineer_init'] else '❌'} Prompt engineer initialization")
            
            # Test API connection with simple query
            try:
                test_prompt = "Test prompt for cotton disease analysis"
                response = self.trainer.model.generate_content(test_prompt)
                test_results["api_connection"] = len(response.text) > 0
                print(f"{'✅' if test_results['api_connection'] else '❌'} API connection")
            except Exception as e:
                print(f"❌ API connection failed: {e}")
                test_results["api_connection"] = False
            
            # Test dataset loading
            total_samples = sum(len(data) for data in self.trainer.training_data.values())
            test_results["dataset_loading"] = total_samples > 0
            print(f"{'✅' if test_results['dataset_loading'] else '❌'} Dataset loading ({total_samples} samples)")
            
        except Exception as e:
            logger.error(f"Basic functionality test failed: {e}")
        
        self.test_results["basic_functionality"] = test_results
        return test_results
    
    def test_few_shot_learning(self) -> Dict[str, Any]:
        """Test few-shot learning capabilities"""
        
        print("\n🎯 Testing Few-Shot Learning")
        print("=" * 50)
        
        test_results = {
            "example_selection": False,
            "prompt_generation": False,
            "training_execution": False,
            "accuracy_score": 0.0,
            "confidence_score": 0.0,
            "processing_time": 0.0
        }
        
        try:
            # Test example selection
            examples = self.expert_system.select_optimal_examples("bacterial_blight", 3)
            test_results["example_selection"] = len(examples) > 0
            print(f"{'✅' if test_results['example_selection'] else '❌'} Example selection ({len(examples)} examples)")
            
            # Test prompt generation
            prompt = self.expert_system.create_few_shot_prompt(
                "expert_diagnosis",
                "test_cotton_leaf.jpg",
                "Analyze this cotton leaf for disease symptoms",
                "bacterial_blight",
                3
            )
            test_results["prompt_generation"] = len(prompt) > 100
            print(f"{'✅' if test_results['prompt_generation'] else '❌'} Prompt generation ({len(prompt)} chars)")
            
            # Test training execution with minimal samples
            print("🔄 Running few-shot training test...")
            start_time = time.time()
            
            training_result = self.trainer.train_with_few_shot_learning(
                num_training_samples=self.test_config["quick_test_samples"],
                num_validation_samples=5,
                few_shot_examples=2
            )
            
            test_results["training_execution"] = training_result.accuracy >= 0.0
            test_results["accuracy_score"] = training_result.accuracy
            test_results["confidence_score"] = np.mean(training_result.confidence_scores)
            test_results["processing_time"] = time.time() - start_time
            
            print(f"{'✅' if test_results['training_execution'] else '❌'} Training execution")
            print(f"📊 Accuracy: {test_results['accuracy_score']:.3f}")
            print(f"📊 Confidence: {test_results['confidence_score']:.3f}")
            print(f"⏱️ Processing time: {test_results['processing_time']:.2f}s")
            
        except Exception as e:
            print(f"❌ Few-shot learning test failed: {e}")
            logger.error(f"Few-shot learning test failed: {e}")
        
        self.test_results["few_shot_learning"] = test_results
        return test_results
    
    def test_prompt_engineering(self) -> Dict[str, Any]:
        """Test prompt engineering capabilities"""
        
        print("\n📝 Testing Prompt Engineering")
        print("=" * 50)
        
        test_results = {
            "template_creation": False,
            "adaptive_generation": False,
            "quality_validation": False,
            "variant_generation": False,
            "optimization": False,
            "quality_score": 0.0
        }
        
        try:
            # Test template availability
            template_count = len(self.prompt_engineer.templates)
            test_results["template_creation"] = template_count > 0
            print(f"{'✅' if test_results['template_creation'] else '❌'} Template creation ({template_count} templates)")
            
            # Test adaptive prompt generation
            context = {
                "image_path": "test_cotton_leaf.jpg",
                "urgency": "medium",
                "field_context": "Mid-season irrigation field",
                "farmer_query": "Plants showing yellowing symptoms"
            }
            
            adaptive_prompt = self.prompt_engineer.generate_adaptive_prompt(context)
            test_results["adaptive_generation"] = len(adaptive_prompt) > 200
            print(f"{'✅' if test_results['adaptive_generation'] else '❌'} Adaptive generation ({len(adaptive_prompt)} chars)")
            
            # Test quality validation
            quality_report = self.prompt_engineer.validate_prompt_quality(adaptive_prompt)
            test_results["quality_validation"] = quality_report["overall_score"] > 0
            test_results["quality_score"] = quality_report["overall_score"]
            print(f"{'✅' if test_results['quality_validation'] else '❌'} Quality validation (score: {test_results['quality_score']:.3f})")
            
            # Test variant generation
            variants = self.prompt_engineer.generate_prompt_variants(adaptive_prompt, 3)
            test_results["variant_generation"] = len(variants) == 3
            print(f"{'✅' if test_results['variant_generation'] else '❌'} Variant generation ({len(variants)} variants)")
            
            # Test optimization
            performance_data = {"accuracy": 0.75, "avg_confidence": 0.70, "response_time": 45.0}
            optimized = self.prompt_engineer.optimize_prompt("expert_pathologist", performance_data)
            test_results["optimization"] = optimized.version.endswith("_opt")
            print(f"{'✅' if test_results['optimization'] else '❌'} Prompt optimization")
            
        except Exception as e:
            print(f"❌ Prompt engineering test failed: {e}")
            logger.error(f"Prompt engineering test failed: {e}")
        
        self.test_results["prompt_engineering"] = test_results
        return test_results
    
    def test_performance_evaluation(self) -> Dict[str, Any]:
        """Test performance evaluation capabilities"""
        
        print("\n📈 Testing Performance Evaluation")
        print("=" * 50)
        
        test_results = {
            "evaluation_execution": False,
            "class_performance": {},
            "overall_accuracy": 0.0,
            "avg_confidence": 0.0,
            "evaluation_time": 0.0
        }
        
        try:
            print("🔄 Running performance evaluation...")
            start_time = time.time()
            
            # Run performance evaluation with limited samples
            evaluation_results = self.trainer.evaluate_model_performance(test_samples=self.test_config["validation_samples"])
            
            test_results["evaluation_execution"] = "overall_accuracy" in evaluation_results
            test_results["overall_accuracy"] = evaluation_results.get("overall_accuracy", 0.0)
            test_results["avg_confidence"] = evaluation_results.get("avg_confidence", 0.0)
            test_results["class_performance"] = evaluation_results.get("class_performance", {})
            test_results["evaluation_time"] = time.time() - start_time
            
            print(f"{'✅' if test_results['evaluation_execution'] else '❌'} Evaluation execution")
            print(f"📊 Overall accuracy: {test_results['overall_accuracy']:.3f}")
            print(f"📊 Average confidence: {test_results['avg_confidence']:.3f}")
            print(f"⏱️ Evaluation time: {test_results['evaluation_time']:.2f}s")
            
            # Print class-specific performance
            for class_name, metrics in test_results["class_performance"].items():
                print(f"   {class_name}: {metrics.get('accuracy', 0.0):.3f} accuracy ({metrics.get('samples', 0)} samples)")
            
        except Exception as e:
            print(f"❌ Performance evaluation test failed: {e}")
            logger.error(f"Performance evaluation test failed: {e}")
        
        self.test_results["performance_evaluation"] = test_results
        return test_results
    
    def test_integration_workflow(self) -> Dict[str, Any]:
        """Test end-to-end integration workflow"""
        
        print("\n🔄 Testing Integration Workflow")
        print("=" * 50)
        
        test_results = {
            "workflow_execution": False,
            "data_flow": False,
            "result_generation": False,
            "report_creation": False,
            "file_operations": False
        }
        
        try:
            # Test complete workflow
            print("1️⃣ Testing data preparation...")
            dataset_analysis = self.expert_system.analyze_dataset_balance()
            test_results["data_flow"] = dataset_analysis["balance_quality"] in ["Good", "Needs Improvement"]
            print(f"   {'✅' if test_results['data_flow'] else '❌'} Dataset balance: {dataset_analysis['balance_quality']}")
            
            print("2️⃣ Testing training execution...")
            training_result = self.trainer.train_with_few_shot_learning(
                num_training_samples=15,
                num_validation_samples=8,
                few_shot_examples=2
            )
            test_results["result_generation"] = training_result.accuracy >= 0.0
            print(f"   {'✅' if test_results['result_generation'] else '❌'} Training result generation")
            
            print("3️⃣ Testing report creation...")
            report = create_training_report(self.trainer)
            test_results["report_creation"] = len(report) > 500
            print(f"   {'✅' if test_results['report_creation'] else '❌'} Report creation ({len(report)} chars)")
            
            print("4️⃣ Testing file operations...")
            # Save training results
            results_file = self.trainer.save_training_results()
            template_file = self.prompt_engineer.save_template_library()
            
            test_results["file_operations"] = (
                Path(results_file).exists() and 
                Path(template_file).exists()
            )
            print(f"   {'✅' if test_results['file_operations'] else '❌'} File operations")
            
            test_results["workflow_execution"] = all([
                test_results["data_flow"],
                test_results["result_generation"],
                test_results["report_creation"],
                test_results["file_operations"]
            ])
            
            print(f"{'✅' if test_results['workflow_execution'] else '❌'} Complete workflow execution")
            
        except Exception as e:
            print(f"❌ Integration workflow test failed: {e}")
            logger.error(f"Integration workflow test failed: {e}")
        
        self.test_results["integration_workflow"] = test_results
        return test_results
    
    def run_comprehensive_test(self) -> Dict[str, Any]:
        """Run comprehensive test suite"""
        
        print("🚀 ADVANCED GEMINI TRAINING - COMPREHENSIVE TEST SUITE")
        print("=" * 70)
        print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"API Key: {self.trainer.api_key[:20] if self.trainer else 'Not available'}...")
        
        # Run all tests
        start_time = time.time()
        
        basic_results = self.test_basic_functionality()
        few_shot_results = self.test_few_shot_learning()
        prompt_results = self.test_prompt_engineering()
        performance_results = self.test_performance_evaluation()
        integration_results = self.test_integration_workflow()
        
        total_time = time.time() - start_time
        
        # Calculate overall results
        all_tests = [basic_results, few_shot_results, prompt_results, performance_results, integration_results]
        
        # Count passed tests
        passed_tests = 0
        total_tests = 0
        
        for test_result in all_tests:
            for key, value in test_result.items():
                if isinstance(value, bool):
                    total_tests += 1
                    if value:
                        passed_tests += 1
        
        pass_rate = passed_tests / total_tests if total_tests > 0 else 0.0
        
        # Comprehensive results
        comprehensive_results = {
            "test_summary": {
                "total_tests": total_tests,
                "passed_tests": passed_tests,
                "pass_rate": pass_rate,
                "total_time": total_time
            },
            "basic_functionality": basic_results,
            "few_shot_learning": few_shot_results,
            "prompt_engineering": prompt_results,
            "performance_evaluation": performance_results,
            "integration_workflow": integration_results,
            "timestamp": datetime.now().isoformat()
        }
        
        # Print summary
        print(f"\n📋 TEST SUMMARY")
        print("=" * 50)
        print(f"Total Tests: {total_tests}")
        print(f"Passed: {passed_tests}")
        print(f"Pass Rate: {pass_rate:.1%}")
        print(f"Total Time: {total_time:.2f} seconds")
        print(f"Status: {'✅ PASSED' if pass_rate >= 0.8 else '❌ NEEDS ATTENTION'}")
        
        # Performance highlights
        if "accuracy_score" in few_shot_results:
            print(f"\n🎯 PERFORMANCE HIGHLIGHTS")
            print(f"Training Accuracy: {few_shot_results['accuracy_score']:.3f}")
            print(f"Confidence Score: {few_shot_results['confidence_score']:.3f}")
            print(f"Prompt Quality: {prompt_results['quality_score']:.3f}")
            
            if performance_results["evaluation_execution"]:
                print(f"Evaluation Accuracy: {performance_results['overall_accuracy']:.3f}")
        
        # Save comprehensive results
        self._save_test_results(comprehensive_results)
        
        return comprehensive_results
    
    def _save_test_results(self, results: Dict[str, Any]) -> str:
        """Save test results to file"""
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"advanced_training_test_results_{timestamp}.json"
        
        with open(filename, 'w') as f:
            json.dump(results, f, indent=2, default=str)
        
        print(f"💾 Test results saved to: {filename}")
        return filename
    
    def generate_test_report(self) -> str:
        """Generate comprehensive test report"""
        
        if not self.test_results:
            return "No test results available. Run tests first."
        
        report = f"""
ADVANCED GEMINI TRAINING - TEST REPORT
======================================

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
API Key: {self.trainer.api_key[:20] if self.trainer else 'N/A'}...
Project: cotton_disease_webapp

EXECUTIVE SUMMARY:
-----------------
The advanced Gemini training system has been tested across multiple dimensions
including basic functionality, few-shot learning, prompt engineering, 
performance evaluation, and integration workflows.

TEST RESULTS OVERVIEW:
---------------------
"""
        
        for test_name, results in self.test_results.items():
            report += f"\n{test_name.upper()}:\n"
            
            for metric, value in results.items():
                if isinstance(value, bool):
                    status = "✅ PASS" if value else "❌ FAIL"
                    report += f"  {metric}: {status}\n"
                elif isinstance(value, (int, float)):
                    report += f"  {metric}: {value:.3f}\n"
        
        report += f"""

RECOMMENDATIONS:
---------------
Based on test results, here are key recommendations:

1. SYSTEM READINESS: {'Ready for production use' if self._calculate_system_readiness() else 'Needs further development'}
2. PERFORMANCE: Monitor accuracy and confidence scores in production
3. OPTIMIZATION: Continue prompt engineering optimization based on usage patterns
4. MONITORING: Implement continuous performance monitoring
5. MAINTENANCE: Regular model retraining with new data

NEXT STEPS:
----------
1. Deploy advanced training system to production environment
2. Set up monitoring and alerting for performance metrics
3. Establish regular retraining schedule
4. Collect user feedback for continuous improvement
"""
        
        return report
    
    def _calculate_system_readiness(self) -> bool:
        """Calculate overall system readiness score"""
        
        if not self.test_results:
            return False
        
        critical_tests = [
            self.test_results.get("basic_functionality", {}).get("api_connection", False),
            self.test_results.get("few_shot_learning", {}).get("training_execution", False),
            self.test_results.get("prompt_engineering", {}).get("adaptive_generation", False),
            self.test_results.get("integration_workflow", {}).get("workflow_execution", False)
        ]
        
        return all(critical_tests)

def run_quick_test():
    """Run quick validation test"""
    
    print("⚡ QUICK VALIDATION TEST")
    print("=" * 30)
    
    suite = AdvancedTrainingTestSuite()
    
    if not suite.setup_test_environment():
        print("❌ Environment setup failed")
        return False
    
    # Run basic functionality test
    basic_results = suite.test_basic_functionality()
    
    # Check critical functionality
    critical_checks = [
        basic_results["trainer_init"],
        basic_results["api_connection"],
        basic_results["dataset_loading"]
    ]
    
    success = all(critical_checks)
    print(f"\n{'✅ QUICK TEST PASSED' if success else '❌ QUICK TEST FAILED'}")
    
    return success

def run_full_test():
    """Run full comprehensive test suite"""
    
    suite = AdvancedTrainingTestSuite()
    
    if not suite.setup_test_environment():
        print("❌ Environment setup failed")
        return False
    
    # Run comprehensive test
    results = suite.run_comprehensive_test()
    
    # Generate and print report
    report = suite.generate_test_report()
    print("\n" + report)
    
    return results["test_summary"]["pass_rate"] >= 0.8

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Advanced Gemini Training Test Suite")
    parser.add_argument("--quick", action="store_true", help="Run quick validation test")
    parser.add_argument("--full", action="store_true", help="Run full comprehensive test")
    
    args = parser.parse_args()
    
    if args.quick:
        success = run_quick_test()
        sys.exit(0 if success else 1)
    elif args.full:
        success = run_full_test()
        sys.exit(0 if success else 1)
    else:
        # Default: run quick test
        print("Running default quick test (use --full for comprehensive testing)")
        success = run_quick_test()
        sys.exit(0 if success else 1)