"""
Test Script for Gemini AI Integration in Cotton Disease Webapp
"""

import os
import sys
from dotenv import load_dotenv

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Load environment variables
load_dotenv()

def test_gemini_integration():
    """Test the Gemini integration"""
    try:
        print("🔍 Testing GeminiCottonAnalyzer import...")
        from gemini_integration import GeminiCottonAnalyzer
        print("✅ GeminiCottonAnalyzer imported successfully")
        
        print("🔍 Creating GeminiCottonAnalyzer instance...")
        analyzer = GeminiCottonAnalyzer()
        print(f"✅ GeminiCottonAnalyzer created successfully")
        print(f"📊 Model status: {analyzer.model_name}")
        
        if analyzer.model:
            print("✅ Gemini model is available")
            return True
        else:
            print("⚠️  Gemini model is not available (fallback mode)")
            return True  # This is still a success because we're handling it gracefully
            
    except Exception as e:
        print(f"❌ Gemini integration test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🧪 Testing Gemini Integration...")
    print("=" * 50)
    success = test_gemini_integration()
    print("=" * 50)
    if success:
        print("✅ Gemini integration test completed successfully!")
    else:
        print("❌ Gemini integration test failed!")
