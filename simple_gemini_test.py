#!/usr/bin/env python3
"""
Simple test script to verify Gemini API connectivity
"""

import os
import sys
import google.generativeai as genai

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Try to load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
    print("✅ Loaded .env file")
except ImportError:
    print("⚠️  python-dotenv not installed, skipping .env loading")

def test_gemini_connection():
    """Test Gemini API connection"""
    # Get API key
    api_key = os.getenv('GEMINI_API_KEY') or "AIzaSyCY2qKdVDRH-9OdN_48BYFiNJgvHDaUblg"
    
    if not api_key:
        print("❌ No API key found")
        return False
    
    print(f"🔑 API Key found: {api_key[:10]}...{api_key[-5:]}")
    
    try:
        # Configure Gemini
        genai.configure(api_key=api_key)
        print("✅ Gemini API configured successfully")
        
        # Test with a simple model first
        print("🔍 Testing with gemini-pro...")
        model = genai.GenerativeModel('gemini-pro')
        
        # Simple test
        response = model.generate_content("Hello, world!")
        print(f"✅ Basic test response: {response.text[:100]}...")
        
        # Test with a more complex prompt
        print("🔍 Testing with complex prompt...")
        response = model.generate_content("What are you and what can you do?")
        print(f"✅ Complex test response: {response.text[:200]}...")
        
        print("🎉 All tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Gemini API test failed: {str(e)}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Gemini API connectivity...")
    print("=" * 50)
    success = test_gemini_connection()
    print("=" * 50)
    if success:
        print("✅ Gemini API is working correctly!")
    else:
        print("❌ Gemini API is not working. Please check your API key and network connection.")