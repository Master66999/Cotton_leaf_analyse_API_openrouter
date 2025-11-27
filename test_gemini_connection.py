import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_gemini_connection():
    """Test Gemini API connection"""
    api_key = os.getenv('GEMINI_API_KEY')
    
    if not api_key:
        print("❌ No API key found")
        return False
    
    try:
        # Configure Gemini
        genai.configure(api_key=api_key)
        print("✅ Gemini API configured successfully")
        
        # Test with the model specified in .env
        model_name = os.getenv('GEMINI_MODEL', 'gemini-2.5-flash')
        print(f"🔍 Testing with model: {model_name}")
        
        # Define relaxed safety settings
        safety_settings = [
            {
                "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                "threshold": "BLOCK_NONE"
            },
            {
                "category": "HARM_CATEGORY_HARASSMENT",
                "threshold": "BLOCK_NONE"
            },
            {
                "category": "HARM_CATEGORY_HATE_SPEECH",
                "threshold": "BLOCK_NONE"
            },
            {
                "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                "threshold": "BLOCK_NONE"
            }
        ]
        
        model = genai.GenerativeModel(model_name, safety_settings=safety_settings)
        
        # Simple test
        response = model.generate_content("Hello, are you working?")
        if response and hasattr(response, 'text') and response.text:
            print(f"✅ Basic test response: {response.text[:100]}...")
            return True
        else:
            print("❌ Model test returned no valid response")
            return False
        
    except Exception as e:
        print(f"❌ Gemini API test failed: {str(e)}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Gemini API connectivity...")
    print("=" * 50)
    success = test_gemini_connection()
    print("=" * 50)
    if success:
        print("✅ Gemini API is working correctly!")
    else:
        print("❌ Gemini API is not working. Please check your API key and network connection.")