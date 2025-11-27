#!/usr/bin/env python3
"""
Test script to check model loading
"""

import os
import sys

# Add current directory to path
sys.path.insert(0, '.')

def test_model_loading():
    """Test model loading"""
    print("🔍 Testing model loading...")
    
    # Remove any testing environment variable
    if 'FLASK_ENV' in os.environ:
        del os.environ['FLASK_ENV']
    
    try:
        from llm_enhanced_analyzer import EnhancedLLMAnalyzer
        print("✅ Successfully imported EnhancedLLMAnalyzer")
        
        # Create analyzer instance
        print("\n🔧 Creating EnhancedLLMAnalyzer instance...")
        analyzer = EnhancedLLMAnalyzer()
        
        print(f"   Model loaded: {analyzer.model is not None}")
        print(f"   Tokenizer loaded: {analyzer.tokenizer is not None}")
        print(f"   Processor loaded: {analyzer.processor is not None}")
        
        if analyzer.model is None:
            print("⚠️  Model components not loaded")
        else:
            print("✅ All model components loaded successfully!")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_model_loading()