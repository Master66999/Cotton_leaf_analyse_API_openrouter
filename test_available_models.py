#!/usr/bin/env python3
"""
Test script to check which Gemini models are actually available
"""

import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_available_models():
    """Test which Gemini models are available"""
    api_key = os.getenv('GEMINI_API_KEY') or "AIzaSyCY2qKdVDRH-9OdN_48BYFiNJgvHDaUblg"
    
    if not api_key:
        print("❌ No API key found")
        return
    
    try:
        genai.configure(api_key=api_key)
        print("✅ Gemini API configured successfully")
        
        print("\n🔍 Testing specific models...")
        models_to_test = [
            'gemini-pro',
            'gemini-1.0-pro',
            'gemini-1.5-pro-latest',
            'gemini-1.5-pro',
            'gemini-1.5-flash-latest',
            'gemini-1.5-flash',
            'gemini-pro-vision'  # This is likely to fail
        ]
        
        working_models = []
        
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
    working_models = test_available_models()
    print("=" * 50)
    if working_models:
        print(f"✅ Found {len(working_models)} working models: {working_models}")
    else:
        print("❌ No working models found")