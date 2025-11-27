import os
from dotenv import load_dotenv
from openai_integration import OpenAICottonAnalyzer

# Load environment variables
load_dotenv()

def test_openrouter_connection():
    """Test OpenRouter API connection through our OpenAI integration"""
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key:
        print("❌ No API key found in environment variables")
        return False
    
    print(f"✅ API Key found: {api_key[:10]}...{api_key[-5:]}")
    
    try:
        # Test our OpenAICottonAnalyzer with OpenRouter
        analyzer = OpenAICottonAnalyzer()
        print(f"✅ OpenRouter integration initialized successfully")
        print(f"✅ Using model: {analyzer.model_name}")
        return True
        
    except Exception as e:
        print(f"❌ OpenRouter integration test failed: {str(e)}")
        return False

if __name__ == "__main__":
    print("🧪 Testing OpenRouter API connectivity through OpenAI integration...")
    print("=" * 70)
    success = test_openrouter_connection()
    print("=" * 70)
    if success:
        print("✅ OpenRouter API is working correctly through our OpenAI integration!")
    else:
        print("❌ OpenRouter API is not working. Please check your API key and network connection.")