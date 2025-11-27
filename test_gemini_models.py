#!/usr/bin/env python3
"""
Test script to check available Gemini models
"""

import google.generativeai as genai
import os

def test_available_models():
    """Test which Gemini models are available"""
    api_key = os.getenv('GEMINI_API_KEY') or "AIzaSyCY2qKdVDRH-9OdN_48BYFiNJgvHDaUblg"
    
    if not api_key:
        print("❌ No API key found")
        return
    
    try:
        genai.configure(api_key=api_key)
        print("✅ Gemini API configured successfully")
        
        print("\n🔍 Listing available models...")
        available_models = []
        working_models = []
        
        for model_info in genai.list_models():
            model_name = model_info.name.replace('models/', '')
            print(f"  - {model_info.name}")
            available_models.append(model_name)
            
            # Check if it supports generateContent
            if 'generateContent' in model_info.supported_generation_methods:
                print(f"    ✓ Supports generateContent")
                
                # Try to initialize and test the model
                try:
                    model = genai.GenerativeModel(model_info.name)
                    response = model.generate_content("Hello, are you working?")
                    if response:
                        print(f"    ✓ Model test successful")
                        working_models.append(model_info.name)
                    else:
                        print(f"    ✗ Model test failed")
                except Exception as e:
                    print(f"    ✗ Model test failed: {str(e)}")
            else:
                print(f"    ✗ Does not support generateContent")
        
        print(f"\n📊 Summary:")
        print(f"  Total models found: {len(available_models)}")
        print(f"  Working models: {len(working_models)}")
        print(f"  Working models list: {working_models}")
        
        return working_models
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return []

if __name__ == "__main__":
    test_available_models()