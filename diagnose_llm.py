#!/usr/bin/env python3
"""
Diagnostic script to check LLM loading issues
"""

import os
import sys

# Add current directory to path
sys.path.insert(0, '.')

def diagnose_llm():
    """Diagnose LLM loading issues"""
    print("Diagnosing LLM loading issues...")
    
    # Check Python environment
    print(f"Python version: {sys.version}")
    print(f"Current working directory: {os.getcwd()}")
    
    # Check if transformers is available
    try:
        import transformers
        print(f"Transformers library available (version: {transformers.__version__})")
    except ImportError as e:
        print(f"Transformers library not available: {e}")
        return
    
    # Check if we can import the specific components
    try:
        from transformers import AutoModel, AutoTokenizer, AutoProcessor
        print("Required transformers components available")
    except ImportError as e:
        print(f"Required transformers components not available: {e}")
        return
    
    # Check if we're in testing mode
    flask_env = os.environ.get('FLASK_ENV', 'Not set')
    print(f"FLASK_ENV: {flask_env}")
    
    # Try to import our analyzer
    try:
        from llm_enhanced_analyzer import EnhancedLLMAnalyzer, TRANSFORMERS_AVAILABLE
        print(f"EnhancedLLMAnalyzer imported successfully")
        print(f"TRANSFORMERS_AVAILABLE: {TRANSFORMERS_AVAILABLE}")
    except Exception as e:
        print(f"Failed to import EnhancedLLMAnalyzer: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # Try to create an instance
    print("\nCreating EnhancedLLMAnalyzer instance...")
    try:
        analyzer = EnhancedLLMAnalyzer()
        print("EnhancedLLMAnalyzer instance created")
        print(f"Model loaded: {analyzer.model is not None}")
        if analyzer.model is None:
            print("Model not loaded - this is expected if there were loading issues")
        else:
            print("Model loaded successfully")
    except Exception as e:
        print(f"Failed to create EnhancedLLMAnalyzer instance: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    diagnose_llm()