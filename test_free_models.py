#!/usr/bin/env python3
"""
Test script to check which free models are available with your API key
"""

import os
from dotenv import load_dotenv
import openai

# Load environment variables
load_dotenv()

def test_free_models():
    """Test which free models are available"""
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
    
    # List of free/low-cost models to try
    free_models = [
        "openchat/openchat-7b",         # OpenChat 7B (free tier)
        "neversleep/noromaid-20b",      # Noromaid 20B (free tier)
        "pygmalionai/mythalion-13b",    # Mythalion 13B (free tier)
        "gryphe/mythomax-l2-13b",       # MythoMax 13B (free tier)
        "undi95/toppy-m-7b",            # Toppy M 7B (free tier)
        "lizpreciatior/lzlv_70b_fp16_hf" # LZLV 70B (free tier)
    ]
    
    available_models = []
    
    print("🔍 Testing free models...")
    for model in free_models:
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
        print(f"\n✅ Available free models: {available_models}")
        print("You can use these models without purchasing credits!")
        return True
    else:
        print("\n❌ No free models are currently available with your account.")
        print("Consider adding credits to your OpenRouter account.")
        return False

if __name__ == "__main__":
    print("🧪 Testing Free Model Availability...")
    print("=" * 50)
    success = test_free_models()
    print("=" * 50)
    if success:
        print("✅ Free models are available for use!")
    else:
        print("❌ No free models available. Consider adding credits.")