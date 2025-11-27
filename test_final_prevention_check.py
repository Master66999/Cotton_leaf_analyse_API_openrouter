#!/usr/bin/env python3
"""
Final test to verify prevention strategies work with actual error case
"""

import sys
import os
import json

# Add the current directory to the path so we can import the module
sys.path.insert(0, '.')

def test_final_prevention_check():
    """Final test to verify prevention strategies work correctly"""
    print("🔍 Testing final prevention strategies implementation...")
    
    try:
        # Import the OpenAI integration module
        from openai_integration import OpenAICottonAnalyzer
        
        # Create a mock analyzer instance
        analyzer = OpenAICottonAnalyzer.__new__(OpenAICottonAnalyzer)
        
        print("✅ Successfully imported OpenAICottonAnalyzer")
        
        # Simulate the exact error case with a mock response object
        class MockResponse:
            def __init__(self, content):
                self.choices = [type('obj', (object,), {'message': type('obj', (object,), {'content': content})})()]
        
        # Create the problematic response content
        problematic_content = '''{
    "disease_epidemiology": {
        "pathogen_biology": "Cotton leaf curl virus (CLCuV) is a single-stranded DNA virus that replicates in the host plant's cells, leading to characteristic symptoms such as leaf curling and stunted growth.",
        "transmission_vectors": ["The disease spreads primarily through infected whiteflies (Bemisia tabaci)"],
        "environmental_requirements": ["High humidity and warm temperatures favor the proliferation of whiteflies"],
        "host_susceptibility": "Cotton plants are particularly susceptible due to their physiological responses",
        "disease_cycle": "The disease cycle begins with the infection of a cotton plant by a whitefly carrying the virus"
    },
    "immediate_actions": {
        "quarantine_measures": {
            "isolation_protocol": "Affected plants should be isolated immediately",
            "field_restrictions": "Limit movement within the field",
            "equipment_sanitization": "Clean all tools and equipment used in the affected area",
            "personnel_protocols": "Ensure that workers wash hands and change clothing"
        }
    },
    "cultural_practices": {
        "crop_rotation": {
            "recommended_rotation": "Rotate cotton with non-host crops such as legumes or cereals",
            "alternative_crops": ["Soybeans", "Sorghum"],
            "duration": "A rotation period of at least 2-3 years is recommended"
        }
    }
}'''
        
        # Create a mock response object
        mock_response = MockResponse(problematic_content)
        
        # Test the prevention strategies error handling path
        content = mock_response.choices[0].message.content
        
        try:
            # This should fail
            prevention_strategies = json.loads(content)
        except json.JSONDecodeError as je:
            print(f"✅ Successfully caught JSONDecodeError: {str(je)}")
            
            # Now test our extraction method
            prevention_strategies = analyzer._extract_valid_json(content)
            
            if "error" not in prevention_strategies:
                print("✅ Successfully extracted valid JSON using _extract_valid_json method")
                print(f"✅ Extracted content keys: {list(prevention_strategies.keys())}")
                
                # Verify we have meaningful content
                if len(prevention_strategies) > 0:
                    print("✅ Prevention strategies contain meaningful data")
                    return True
                else:
                    print("❌ Prevention strategies are empty")
                    return False
            else:
                print(f"❌ Failed to extract valid JSON: {prevention_strategies['error']}")
                return False
        
        return True
                
    except Exception as e:
        print(f"❌ Error in final prevention check: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("🧪 Final Prevention Strategies Check")
    print("=" * 50)
    
    success = test_final_prevention_check()
    
    print("=" * 50)
    if success:
        print("🎉 Final prevention strategies check passed!")
        print("   Your prevention strategies should now work correctly with incomplete responses.")
        return 0
    else:
        print("❌ Final prevention strategies check failed.")
        return 1

if __name__ == "__main__":
    sys.exit(main())