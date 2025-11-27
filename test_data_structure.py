"""
Quick test to verify the actual data structure from the cotton disease analyzer
"""

import sys
import os
import json

# Add current directory to path so we can import our modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from cotton_disease_analyzer import CottonDiseaseAnalyzer

def test_analyzer_output():
    """Test what the analyzer actually returns"""
    print("🔬 Testing Cotton Disease Analyzer Output Structure")
    print("=" * 60)
    
    try:
        # Initialize analyzer
        analyzer = CottonDiseaseAnalyzer()
        print("✅ Analyzer initialized successfully")
        
        # Since we don't have a real image, let's test the detailed analysis method directly
        print("\n📊 Testing detailed analysis structure...")
        
        # Test with bacterial_blight
        test_cases = ["bacterial_blight", "curl_virus", "healthy"]
        
        for disease_class in test_cases:
            print(f"\n🧪 Testing {disease_class}:")
            print("-" * 40)
            
            # Get detailed analysis
            detailed_analysis = analyzer.get_detailed_analysis(disease_class, 0.9, None)
            
            # Print structure
            print(f"Analysis Type: {detailed_analysis.get('analysis_type', 'Unknown')}")
            
            # Check for recovery data
            recovery_keys = []
            if 'recovery' in detailed_analysis:
                recovery_keys.append('recovery')
            if 'recovery_suggestions' in detailed_analysis:
                recovery_keys.append('recovery_suggestions')
            
            print(f"Recovery Keys Found: {recovery_keys}")
            if recovery_keys:
                recovery_data = detailed_analysis.get(recovery_keys[0], [])
                print(f"Recovery Data Type: {type(recovery_data)}")
                print(f"Recovery Count: {len(recovery_data) if isinstance(recovery_data, list) else 'Not a list'}")
                if isinstance(recovery_data, list) and recovery_data:
                    print(f"First Recovery Item: {recovery_data[0][:60]}...")
            
            # Check for prevention data
            prevention_keys = []
            if 'prevention' in detailed_analysis:
                prevention_keys.append('prevention')
            if 'prevention_methods' in detailed_analysis:
                prevention_keys.append('prevention_methods')
            
            print(f"Prevention Keys Found: {prevention_keys}")
            if prevention_keys:
                prevention_data = detailed_analysis.get(prevention_keys[0], [])
                print(f"Prevention Data Type: {type(prevention_data)}")
                print(f"Prevention Count: {len(prevention_data) if isinstance(prevention_data, list) else 'Not a list'}")
                if isinstance(prevention_data, list) and prevention_data:
                    print(f"First Prevention Item: {prevention_data[0][:60]}...")
            
            # Check description
            if 'description' in detailed_analysis:
                desc = detailed_analysis['description']
                print(f"Description: {desc[:80]}...")
            
            print()
    
    except Exception as e:
        print(f"❌ Error testing analyzer: {e}")
        import traceback
        traceback.print_exc()

def test_template_structure():
    """Test what templates expect vs what we provide"""
    print("\n🎭 Template Structure Analysis")
    print("=" * 60)
    
    # Simulate what the analyzer returns
    sample_result = {
        "success": True,
        "predicted_class": "bacterial_blight",
        "confidence": 94.2,
        "analysis": {
            "analysis_type": "Standard Database + LLM",
            "disease_name": "Bacterial Blight",
            "description": "Test description",
            "symptoms": ["Symptom 1", "Symptom 2"],
            "recovery": ["Recovery step 1", "Recovery step 2"],  # From fallback method
            "prevention": ["Prevention 1", "Prevention 2"]      # From fallback method
        }
    }
    
    print("📝 Template Access Patterns:")
    print("-" * 40)
    
    # Test template access patterns
    analysis = sample_result["analysis"]
    
    # Test recovery access
    recovery_steps = (analysis.get("recovery") or 
                     analysis.get("recovery_suggestions") or 
                     ["Default recovery"])
    print(f"✅ Recovery Steps Found: {len(recovery_steps)} items")
    print(f"   First: {recovery_steps[0]}")
    
    # Test prevention access  
    prevention_methods = (analysis.get("prevention") or 
                         analysis.get("prevention_methods") or 
                         ["Default prevention"])
    print(f"✅ Prevention Methods Found: {len(prevention_methods)} items")
    print(f"   First: {prevention_methods[0]}")
    
    # Test description access
    description = (analysis.get("description") or 
                  "Default description")
    print(f"✅ Description Found: {description[:50]}...")

if __name__ == "__main__":
    test_analyzer_output()
    test_template_structure()
    
    print("\n🎯 Summary:")
    print("- Templates now check for both 'recovery' and 'recovery_suggestions'")
    print("- Templates now check for both 'prevention' and 'prevention_methods'") 
    print("- Fallback content is provided when data is missing")
    print("- Visit http://localhost:5001 to see the demo in action")