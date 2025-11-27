import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Check if API key is set
api_key = os.getenv('GEMINI_API_KEY')
if api_key:
    print("✅ API Key is set")
    print(f"🔑 API Key (first 10 chars): {api_key[:10]}...")
    print(f"📏 API Key length: {len(api_key)}")
else:
    print("❌ API Key is not set")
    print("Please check your .env file")

# Also check the model setting
model = os.getenv('GEMINI_MODEL')
if model:
    print(f"🤖 Model setting: {model}")
else:
    print("🤖 No specific model setting found")