#!/usr/bin/env python3
"""
Test script to check which models are available with your API key
"""

import os
from dotenv import load_dotenv
import openai

# Load environment variables
load_dotenv()

def check_all_models():
    """Check which models are available"""
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key:
        print("❌ No API key found in environment variables")
        return False
    
    print(f"✅ API Key found: {api_key[:10]}...{api_key[-5:]}")
    
    # Configure OpenAI with OpenRouter
    client = openai.OpenAI(
        api_key=api_key,
        base_url="https://openrouter.ai/api/v1"
    )
    
    # List of models to try (including some that might work without credits)
    models_to_try = [
        "openai/gpt-3.5-turbo",         # OpenAI GPT-3.5 Turbo (cheapest)
        "meta-llama/llama-3-8b-instruct",  # Meta Llama 3 8B (cheaper)
        "mistralai/mistral-7b-instruct",   # Mistral 7B
        "microsoft/phi-3-mini-128k-instruct", # Microsoft Phi-3 Mini
        "openchat/openchat-7b",         # OpenChat 7B
        "neversleep/noromaid-20b",      # Noromaid 20B
        "pygmalionai/mythalion-13b",    # Mythalion 13B
        "gryphe/mythomax-l2-13b",       # MythoMax 13B
        "undi95/toppy-m-7b",            # Toppy M 7B
        "lizpreciatior/lzlv_70b_fp16_hf" # LZLV 70B
    ]
    
    available_models = []
    
    print("🔍 Testing models...")
    for model in models_to_try:
        try:
            print(f"  Testing {model}...")
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": "Hello, are you working?"}],
                max_tokens=10
            )
            print(f"  ✅ {model} is available")
            available_models.append(model)
        except Exception as e:
            error_str = str(e)
            if "402" in error_str:
                print(f"  💳 {model} requires credits")
            elif "404" in error_str or "400" in error_str:
                print(f"  ⚠️  {model} not available: {error_str[:50]}...")
            else:
                print(f"  ⚠️  {model} not available: {error_str[:50]}...")
    
    if available_models:
        print(f"\n✅ Available models: {available_models}")
        print("You can use these models!")
        return True
    else:
        print("\n❌ No models are currently available with your account.")
        print("\n💡 Solutions:")
        print("   1. Add credits to your OpenRouter account at https://openrouter.ai/settings/credits")
        print("   2. Check if you're using the correct API key")
        print("   3. Verify your account status at https://openrouter.ai/settings")
        return False

if __name__ == "__main__":
    print("🧪 Checking Model Availability...")
    print("=" * 50)
    success = check_all_models()
    print("=" * 50)
    if success:
        print("✅ Some models are available for use!")
    else:
        print("❌ No models available.")