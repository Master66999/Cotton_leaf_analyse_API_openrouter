import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_working_models():
    """Get a list of working Gemini models"""
    api_key = os.getenv('GEMINI_API_KEY')
    
    if not api_key:
        print("❌ No API key found")
        return []
    
    try:
        # Configure Gemini
        genai.configure(api_key=api_key)
        print("✅ Gemini API configured successfully")
        
        print("\n🔍 Testing available models...")
        working_models = []
        
        # List some of the most likely working models
        models_to_test = [
            'gemini-2.5-flash',
            'gemini-2.5-pro',
            'gemini-2.0-flash',
            'gemini-2.0-pro-exp',
            'gemini-flash-latest',
            'gemini-pro-latest',
            'gemini-1.5-flash',
            'gemini-1.5-pro',
            'gemini-pro',
            'gemini-1.0-pro'
        ]
        
        for model_name in models_to_test:
            try:
                model = genai.GenerativeModel(model_name)
                # Test with a simple prompt
                response = model.generate_content("Hello, are you working?", generation_config={"max_output_tokens": 10})
                if response and response.text:
                    print(f"✅ Model {model_name} is working")
                    working_models.append(model_name)
                else:
                    print(f"❌ Model {model_name} test returned no response")
            except Exception as e:
                print(f"❌ Model {model_name} not available: {str(e)}")
        
        print(f"\n📊 Working models: {working_models}")
        return working_models
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return []

if __name__ == "__main__":
    print("🧪 Testing available Gemini models...")
    print("=" * 50)
    working_models = get_working_models()
    print("=" * 50)
    if working_models:
        print(f"✅ Found {len(working_models)} working models:")
        for model in working_models:
            print(f"  - {model}")
        # Suggest the best model to use
        best_model = working_models[0] if working_models else None
        if best_model:
            print(f"\n🚀 Recommended model: {best_model}")
    else:
        print("❌ No working models found")