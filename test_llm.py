import os
import sys

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from llm_enhanced_analyzer import EnhancedLLMAnalyzer

def test_llm_loading():
    """Test if the LLM model loads correctly"""
    print("Testing LLM model loading...")
    
    # Set testing environment variable to avoid actual model loading in test
    os.environ['FLASK_ENV'] = 'testing'
    
    try:
        analyzer = EnhancedLLMAnalyzer()
        print("✅ LLM Analyzer created successfully in testing mode")
        
        # Test without testing mode
        os.environ.pop('FLASK_ENV', None)
        print("\nTesting actual model loading...")
        analyzer_real = EnhancedLLMAnalyzer()
        
        if analyzer_real.model is None:
            print("⚠️  Model not loaded, but no error occurred")
        else:
            print("✅ Model loaded successfully")
            
    except Exception as e:
        print(f"❌ Error loading LLM: {e}")

if __name__ == "__main__":
    test_llm_loading()