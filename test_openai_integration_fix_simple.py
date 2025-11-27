#!/usr/bin/env python3
"""
Simple test script to verify that the OpenAI integration fix works correctly
"""

import sys
import os

# Add the current directory to the path so we can import the module
sys.path.insert(0, '.')

def test_openai_integration_fix():
    """Test that the OpenAI integration fix works correctly"""
    print("🔍 Testing OpenAI integration fix...")
    
    try:
        # Import the OpenAI integration module
        from openai_integration import OpenAICottonAnalyzer
        
        # Create a mock analyzer instance
        analyzer = OpenAICottonAnalyzer.__new__(OpenAICottonAnalyzer)
        
        # Test the _extract_valid_json method
        print("✅ Successfully imported OpenAICottonAnalyzer")
        
        # Sample valid JSON response
        valid_response = '''{
    "test_section": {
        "field1": "value1",
        "field2": ["item1", "item2"]
    },
    "another_section": {
        "nested_object": {
            "nested_field": "nested_value"
        }
    }
}'''
        
        # Test with valid JSON
        result = analyzer._extract_valid_json(valid_response)
        
        if "error" in result:
            print(f"❌ Failed to extract valid JSON from valid response: {result['error']}")
            return False
        else:
            print("✅ Successfully extracted valid JSON from valid response")
            print(f"✅ Extracted result keys: {list(result.keys())}")
            return True
                
    except Exception as e:
        print(f"❌ Error testing OpenAI integration fix: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("🧪 Simple OpenAI Integration Fix Test")
    print("=" * 50)
    
    success = test_openai_integration_fix()
    
    print("=" * 50)
    if success:
        print("🎉 Simple OpenAI integration fix test passed! The OpenAI integration should now handle responses correctly.")
        return 0
    else:
        print("❌ Simple OpenAI integration fix test failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())