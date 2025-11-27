#!/usr/bin/env python3
"""
Verification script for OpenRouter integration
This script verifies that all components are properly configured to work with OpenRouter
"""

import os
import sys
from dotenv import load_dotenv
import openai

def check_env_file():
    """Check if .env file exists and has the correct API key"""
    print("🔍 Checking .env file...")
    
    # Define possible paths for the .env file
    possible_paths = [
        '.env',
        'cotton_disease_webapp/.env',
        '../cotton_disease_webapp/.env',
        'main_reult (2)/main_reult (2)/main_reult/cotton_disease_webapp/.env',
        'c:\\Users\\lawan\\Downloads\\temp_CEP\\main_reult (2)\\main_reult (2)\\main_reult\\cotton_disease_webapp\\.env'
    ]
    
    env_path = None
    for path in possible_paths:
        if os.path.exists(path):
            env_path = path
            break
    
    if not env_path:
        print("❌ .env file not found in any expected location")
        return False
    
    print(f"✅ .env file found at: {env_path}")
    
    # Load environment variables
    load_dotenv(env_path)
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key:
        print("❌ OPENAI_API_KEY not found in .env file")
        return False
    
    if not api_key.startswith('sk-or-v1-'):
        print("⚠️  API key found but doesn't look like an OpenRouter key")
        return False
    
    print(f"✅ OpenRouter API key found: {api_key[:15]}...{api_key[-10:]}")
    return True

def check_openai_client():
    """Test OpenAI client with OpenRouter configuration"""
    print("\n🔍 Testing OpenAI client with OpenRouter...")
    
    load_dotenv()
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key:
        print("❌ No API key available")
        return False
    
    try:
        client = openai.OpenAI(
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1"
        )
        
        response = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=[{"role": "user", "content": "Say 'OpenRouter integration successful' in one word."}],
            max_tokens=15
        )
        
        print(f"✅ OpenAI client working: {response.choices[0].message.content.strip()}")
        return True
        
    except Exception as e:
        print(f"❌ OpenAI client test failed: {str(e)}")
        return False

def check_custom_analyzer():
    """Test custom OpenAICottonAnalyzer class"""
    print("\n🔍 Testing custom OpenAICottonAnalyzer...")
    
    try:
        # Add current directory to path
        sys.path.insert(0, '.')
        
        from openai_integration import OpenAICottonAnalyzer
        
        analyzer = OpenAICottonAnalyzer()
        
        if analyzer.model_name == "unavailable":
            print("❌ Analyzer failed to initialize")
            return False
            
        print(f"✅ OpenAICottonAnalyzer working with model: {analyzer.model_name}")
        return True
        
    except Exception as e:
        print(f"❌ Custom analyzer test failed: {str(e)}")
        return False

def main():
    """Main verification function"""
    print("🧪 OpenRouter Integration Verification")
    print("=" * 50)
    
    checks = [
        check_env_file,
        check_openai_client,
        check_custom_analyzer
    ]
    
    results = []
    for check in checks:
        results.append(check())
    
    print("\n" + "=" * 50)
    if all(results):
        print("🎉 All checks passed! OpenRouter integration is working correctly.")
        return 0
    else:
        print("❌ Some checks failed. Please review the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())