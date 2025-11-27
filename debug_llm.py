#!/usr/bin/env python3
"""
Debug script to identify why LLM model loading is failing
"""

import os
import sys

# Add current directory to path
sys.path.insert(0, '.')

def debug_llm_loading():
    """Debug the LLM loading issue"""
    print("🔍 Debugging LLM model loading...")
    
    # Check if transformers is available
    try:
        from transformers import AutoModel, AutoTokenizer, AutoProcessor
        print("✅ Transformers library is available")
        import transformers
        print(f"   Version: {transformers.__version__}")
    except ImportError as e:
        print(f"❌ Transformers library import failed: {e}")
        return
    
    # Check if we're in testing mode
    if os.environ.get('FLASK_ENV') == 'testing':
        print("ℹ️  FLASK_ENV is set to 'testing' - model loading will be skipped")
    else:
        print("ℹ️  FLASK_ENV is not set to 'testing' - attempting model loading")
    
    # Try to import the analyzer
    try:
        from llm_enhanced_analyzer import EnhancedLLMAnalyzer, TRANSFORMERS_AVAILABLE
        print(f"✅ Successfully imported EnhancedLLMAnalyzer")
        print(f"   TRANSFORMERS_AVAILABLE: {TRANSFORMERS_AVAILABLE}")
        
        # Create analyzer instance
        print("\n🔧 Creating EnhancedLLMAnalyzer instance...")
        analyzer = EnhancedLLMAnalyzer()
        
        print(f"   Model object: {analyzer.model}")
        print(f"   Tokenizer object: {analyzer.tokenizer}")
        print(f"   Processor object: {analyzer.processor}")
        
        if analyzer.model is None:
            print("⚠️  Model not loaded - checking why...")
        else:
            print("✅ Model loaded successfully!")
            
    except Exception as e:
        print(f"❌ Error creating EnhancedLLMAnalyzer: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_llm_loading()