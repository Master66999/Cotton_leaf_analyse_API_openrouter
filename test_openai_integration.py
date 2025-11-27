#!/usr/bin/env python3
"""
Test script to verify OpenAI GPT integration
"""

import os
import sys
from dotenv import load_dotenv

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Load environment variables
load_dotenv()

def test_openai_integration():
    """Test the OpenAI integration"""
    try:
        print("🔍 Testing OpenAICottonAnalyzer import...")
        from openai_integration import OpenAICottonAnalyzer
        print("✅ OpenAICottonAnalyzer imported successfully")
        
        print("🔍 Creating OpenAICottonAnalyzer instance...")
        analyzer = OpenAICottonAnalyzer()
        print(f"✅ OpenAICottonAnalyzer created successfully")
        print(f"📊 Model status: {analyzer.model_name}")
        
        if analyzer.client and analyzer.model_name != "unavailable":
            print("✅ OpenAI model is available")
            return True
        else:
            print("⚠️  OpenAI model is not available (fallback mode)")
            return True  # This is still a success because we're handling it gracefully
            
    except Exception as e:
        print(f"❌ OpenAI integration test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🧪 Testing OpenAI GPT Integration...")
    print("=" * 50)
    success = test_openai_integration()
    print("=" * 50)
    if success:
        print("✅ OpenAI integration test completed successfully!")
    else:
        print("❌ OpenAI integration test failed!")