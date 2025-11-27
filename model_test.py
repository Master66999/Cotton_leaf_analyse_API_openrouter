import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_models():
    api_key = os.getenv('GEMINI_API_KEY') or "AIzaSyCY2qKdVDRH-9OdN_48BYFiNJgvHDaUblg"
    
    if not api_key:
        print("❌ No API key found")
        return
    
    try:
        genai.configure(api_key=api_key)
        print("✅ Gemini API configured successfully")
        
        # Test a simple model
        print("Testing gemini-pro...")
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content("Hello, are you working?")
        print(f"Response: {response.text[:100]}...")
        
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    test_models()