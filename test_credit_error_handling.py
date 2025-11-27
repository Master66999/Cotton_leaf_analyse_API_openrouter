#!/usr/bin/env python3
"""
Test script to verify that the credit error handling works correctly
"""

import sys
import os

# Add the current directory to the path so we can import the module
sys.path.insert(0, '.')

def test_credit_error_handling():
    """Test that the credit error handling works correctly"""
    print("🔍 Testing credit error handling...")
    
    try:
        # Import the OpenAI integration module
        from openai_integration import OpenAICottonAnalyzer
        
        print("✅ Successfully imported OpenAICottonAnalyzer")
        
        # Create a mock analyzer instance to test the error messages
        analyzer = OpenAICottonAnalyzer.__new__(OpenAICottonAnalyzer)
        analyzer.client = None
        analyzer.model_name = "unavailable"
        
        # Test the analyze_cotton_disease method error handling
        result = analyzer.analyze_cotton_disease("test_image.jpg")
        
        if "error" in result and "credits" in result["disease_identification"]["reasoning"]:
            print("✅ Credit error handling works correctly for disease analysis")
        else:
            print("❌ Credit error handling failed for disease analysis")
            print(f"Result: {result}")
            return False
            
        # Test the get_fertilizer_recommendations method error handling
        result = analyzer.get_fertilizer_recommendations({})
        
        if "error" in result and "credits" in result["recommendation"]:
            print("✅ Credit error handling works correctly for fertilizer recommendations")
        else:
            print("❌ Credit error handling failed for fertilizer recommendations")
            print(f"Result: {result}")
            return False
            
        # Test the get_prevention_strategies method error handling
        result = analyzer.get_prevention_strategies({})
        
        if "error" in result and "credits" in result["recommendation"]:
            print("✅ Credit error handling works correctly for prevention strategies")
        else:
            print("❌ Credit error handling failed for prevention strategies")
            print(f"Result: {result}")
            return False
            
        print("✅ All credit error handling tests passed")
        return True
                
    except Exception as e:
        print(f"❌ Error testing credit error handling: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("🧪 Credit Error Handling Test")
    print("=" * 50)
    
    success = test_credit_error_handling()
    
    print("=" * 50)
    if success:
        print("🎉 Credit error handling test passed! The OpenAI integration should now provide better error messages.")
        return 0
    else:
        print("❌ Credit error handling test failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())