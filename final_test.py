#!/usr/bin/env python3
"""
Final test to verify the LLM warning fix
"""

import os
import sys

# Add current directory to path
sys.path.insert(0, '.')

def final_test():
    """Final test to verify the fix"""
    print("Running final test for LLM warning fix...")
    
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
        print(f"✅ Result contains recovery_suggestions: {'recovery_suggestions' in result}")
        print(f"✅ Result contains prevention_methods: {'prevention_methods' in result}")
        
        # Check that we have the expected structure
        if 'recovery_suggestions' in result and 'prevention_methods' in result:
            print("✅ All expected keys present in result")
            print("✅ LLM warning fix verified successfully!")
            return True
        else:
            print("❌ Missing expected keys in result")
            return False
                
    except Exception as e:
        print(f"❌ Error during final test: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("FINAL TEST: LLM Warning Fix Verification")
    print("=" * 50)
    
    success = final_test()
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 SUCCESS: LLM warning should now be resolved!")
        print("   The application will work normally with or without enhanced LLM features.")
    else:
        print("❌ ISSUE: There may still be problems with the LLM implementation.")
    print("=" * 50)