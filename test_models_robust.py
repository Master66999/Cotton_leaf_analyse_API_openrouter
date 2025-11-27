import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_models_robustly():
    """Test models robustly to find working ones"""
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
            'gemini-2.0-flash',
            'gemini-flash-latest',
            'gemini-pro-latest',
            'gemini-1.5-pro',
            'gemini-pro',
            'gemini-1.0-pro'
        ]
        
        for model_name in models_to_test:
            try:
                print(f"🔍 Testing model: {model_name}")
                model = genai.GenerativeModel(model_name)
                # Test with a simple prompt
                response = model.generate_content("Hello, are you working?", generation_config={"max_output_tokens": 10})
                
                # Check if we got a valid response
                if response and hasattr(response, 'candidates') and len(response.candidates) > 0:
                    candidate = response.candidates[0]
                    if hasattr(candidate, 'finish_reason') and candidate.finish_reason == 2:  # FinishReason.SAFETY
                        print(f"⚠️  Model {model_name} blocked by safety filters")
                        continue
                    elif hasattr(response, 'text') and response.text:
                        print(f"✅ Model {model_name} is working")
                        working_models.append(model_name)
                    else:
                        print(f"❌ Model {model_name} test returned no valid response")
                else:
                    print(f"❌ Model {model_name} test returned no candidates")
                        
            except Exception as e:
                print(f"❌ Model {model_name} not available: {str(e)}")
        
        print(f"\n📊 Working models: {working_models}")
        return working_models
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return []

if __name__ == "__main__":
    print("🧪 Testing available Gemini models (robust version)...")
    print("=" * 50)
    working_models = test_models_robustly()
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