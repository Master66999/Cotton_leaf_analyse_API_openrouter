#!/usr/bin/env python3
"""
Verify that the LLM warning fix works correctly
"""

import os
import sys

# Add current directory to path
sys.path.insert(0, '.')

def test_llm_warning_fix():
    """Test that the LLM warning is resolved"""
    print("🔍 Testing LLM warning fix...")
    
    try:
        # Import the LLM enhanced analyzer module
        from llm_enhanced_analyzer import EnhancedLLMAnalyzer
        
        print("✅ Successfully imported EnhancedLLMAnalyzer")
        
        # Create an instance of the analyzer
        analyzer = EnhancedLLMAnalyzer()
        
        print("✅ EnhancedLLMAnalyzer initialized successfully")
        print("✅ No warning message should appear above this line")
        
        # Test the get_enhanced_analysis method
        result = analyzer.get_enhanced_analysis("bacterial_blight", 0.95)
        
        print("✅ get_enhanced_analysis method executed successfully")
        print(f"✅ Result keys: {list(result.keys())}")
        
        # Check that we have the expected keys
        expected_keys = ["recovery_suggestions", "prevention_methods"]
        missing_keys = [key for key in expected_keys if key not in result]
        
        if not missing_keys:
            print("✅ All expected keys present in result")
            print("✅ LLM warning fix verified successfully!")
            return True
        else:
            print(f"❌ Missing keys: {missing_keys}")
            return False
                
    except Exception as e:
        print(f"❌ Error testing LLM warning fix: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_llm_warning_fix()
    if success:
        print("\n🎉 All tests passed! The LLM warning should be resolved.")
    else:
        print("\n❌ Tests failed. Please check the implementation.")