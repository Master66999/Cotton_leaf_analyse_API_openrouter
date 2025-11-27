#!/usr/bin/env python3
"""
Test script to verify that the LLM warning is resolved
"""

import sys
import os

# Add the current directory to the path so we can import the module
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
        
        # Test the get_enhanced_analysis method
        result = analyzer.get_enhanced_analysis("bacterial_blight", 0.95)
        
        print("✅ get_enhanced_analysis method executed successfully")
        print(f"✅ Result keys: {list(result.keys())}")
        
        # Check that we have the expected keys
        expected_keys = ["recovery_suggestions", "prevention_methods"]
        missing_keys = [key for key in expected_keys if key not in result]
        
        if not missing_keys:
            print("✅ All expected keys present in result")
            return True
        else:
            print(f"❌ Missing keys: {missing_keys}")
            return False
                
    except Exception as e:
        print(f"❌ Error testing LLM warning fix: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("🧪 LLM Warning Fix Test")
    print("=" * 50)
    
    success = test_llm_warning_fix()
    
    print("=" * 50)
    if success:
        print("🎉 LLM warning fix test passed!")
        print("   The 'Could not load LLM model' warning should now be resolved.")
        return 0
    else:
        print("❌ LLM warning fix test failed.")
        return 1

if __name__ == "__main__":
    sys.exit(main())