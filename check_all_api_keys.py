import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("🔍 Checking API Key Configuration...")
print("=" * 50)

# Check OpenAI API key
openai_key = os.getenv('OPENAI_API_KEY')
if openai_key:
    print("✅ OpenAI API Key is set")
    print(f"🔑 OpenAI API Key (first 10 chars): {openai_key[:10]}...")
    print(f"📏 OpenAI API Key length: {len(openai_key)}")
else:
    print("❌ OpenAI API Key is not set")
    print("Please check your .env file for OPENAI_API_KEY")

print("-" * 30)

# Check Gemini API key
gemini_key = os.getenv('GEMINI_API_KEY')
if gemini_key:
    print("✅ Gemini API Key is set")
    print(f"🔑 Gemini API Key (first 10 chars): {gemini_key[:10]}...")
    print(f"📏 Gemini API Key length: {len(gemini_key)}")
else:
    print("❌ Gemini API Key is not set")
    print("Please check your .env file for GEMINI_API_KEY")

print("-" * 30)

# Check model settings
openai_model = os.getenv('OPENAI_MODEL')
if openai_model:
    print(f"🤖 OpenAI Model setting: {openai_model}")
else:
    print("🤖 No specific OpenAI model setting found")

gemini_model = os.getenv('GEMINI_MODEL')
if gemini_model:
    print(f"🤖 Gemini Model setting: {gemini_model}")
else:
    print("🤖 No specific Gemini model setting found")

print("=" * 50)
print("✅ API Key check completed!")