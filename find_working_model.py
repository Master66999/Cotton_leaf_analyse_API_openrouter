import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def find_working_model():
    """Find a working Gemini model with relaxed safety settings"""
    api_key = os.getenv('GEMINI_API_KEY')
    
    if not api_key:
        print("❌ No API key found")
        return None
    
    try:
        # Configure Gemini
        genai.configure(api_key=api_key)
        print("✅ Gemini API configured successfully")
        
        # Define relaxed safety settings
        safety_settings = [
            {
                "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                "threshold": "BLOCK_ONLY_HIGH"
            },
            {
                "category": "HARM_CATEGORY_HARASSMENT",
                "threshold": "BLOCK_ONLY_HIGH"
            },
            {
                "category": "HARM_CATEGORY_HATE_SPEECH",
                "threshold": "BLOCK_ONLY_HIGH"
            },
            {
                "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                "threshold": "BLOCK_ONLY_HIGH"
            }
        ]
        
        print("\n🔍 Testing available models with relaxed safety settings...")
        
        # List some models to test
        models_to_test = [
            'gemini-2.5-flash',
            'gemini-2.5-pro',
            'gemini-2.0-flash-exp',
            'gemini-2.0-pro-exp',
            'gemini-exp-1206',
            'gemini-1.5-flash',
            'gemini-1.5-pro',
            'gemini-pro',
            'gemini-1.0-pro'
        ]
        
        for model_name in models_to_test:
            try:
                print(f"🔍 Testing model: {model_name}")
                model = genai.GenerativeModel(model_name, safety_settings=safety_settings)
                # Test with a simple prompt
                response = model.generate_content("Hello, are you working?", generation_config={"max_output_tokens": 10})
                
                # Check if we got a valid response
                if response and hasattr(response, 'candidates') and len(response.candidates) > 0:
                    candidate = response.candidates[0]
                    if hasattr(candidate, 'finish_reason') and candidate.finish_reason == 2:  # FinishReason.SAFETY
                        print(f"⚠️  Model {model_name} blocked by safety filters")
                        continue
                    elif hasattr(response, 'text') and response.text:
                        print(f"✅ Model {model_name} is working: {response.text[:50]}...")
                        return model_name
                    else:
                        print(f"❌ Model {model_name} test returned no valid response")
                        continue
                else:
                    print(f"❌ Model {model_name} test returned no candidates")
                    continue
                        
            except Exception as e:
                print(f"❌ Model {model_name} not available: {str(e)}")
                continue
        
        print("❌ No working models found")
        return None
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None

if __name__ == "__main__":
    print("🔍 Finding a working Gemini model...")
    print("=" * 50)
    working_model = find_working_model()
    print("=" * 50)
    if working_model:
        print(f"✅ Found working model: {working_model}")
        print(f"🚀 Update your .env file to use GEMINI_MODEL={working_model}")
    else:
        print("❌ No working models found")