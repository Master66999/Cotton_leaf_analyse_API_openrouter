import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def list_available_models():
    """List available Gemini models"""
    api_key = os.getenv('GEMINI_API_KEY')
    
    if not api_key:
        print("❌ No API key found")
        return []
    
    try:
        # Configure Gemini
        genai.configure(api_key=api_key)
        print("✅ Gemini API configured successfully")
        
        print("\n🔍 Listing available models...")
        available_models = []
        
        for model_info in genai.list_models():
            model_name = model_info.name.replace('models/', '')
            print(f"  - {model_name}")
            available_models.append(model_name)
            
            # Check if it supports generateContent
            if 'generateContent' in model_info.supported_generation_methods:
                print(f"    ✓ Supports generateContent")
            else:
                print(f"    ✗ Does not support generateContent")
        
        print(f"\n📊 Summary:")
        print(f"  Total models found: {len(available_models)}")
        
        # Filter models that support generateContent
        working_models = [model for model in available_models if any(method == 'generateContent' for method in genai.get_model(f"models/{model}").supported_generation_methods)]
        print(f"  Models supporting generateContent: {len(working_models)}")
        print(f"  Working models: {working_models}")
        
        return working_models
        
    except Exception as e:
        print(f"❌ Error listing models: {str(e)}")
        return []

if __name__ == "__main__":
    print("📋 Listing available Gemini models...")
    print("=" * 50)
    working_models = list_available_models()
    print("=" * 50)
    if working_models:
        print(f"✅ Found {len(working_models)} working models:")
        for model in working_models:
            print(f"  - {model}")
    else:
        print("❌ No working models found")