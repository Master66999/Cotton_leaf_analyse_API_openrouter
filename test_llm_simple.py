import sys
import os

# Test transformers import
try:
    from transformers import AutoModel, AutoTokenizer, AutoProcessor
    print("✅ Transformers imported successfully")
    print("Transformers components available:")
    print("- AutoModel")
    print("- AutoTokenizer") 
    print("- AutoProcessor")
except ImportError as e:
    print(f"❌ Transformers import failed: {e}")
    sys.exit(1)

# Test model loading
print("\nTesting Florence model loading...")
try:
    model_name = "microsoft/Florence-2-base"
    print(f"Loading model: {model_name}")
    
    # Just testing if we can access the model classes
    from transformers import AutoModel
    print("✅ Model classes accessible")
    
    # Skip actual model loading in this simple test
    print("Skipping actual model download for quick test")
    
except Exception as e:
    print(f"❌ Model loading test failed: {e}")

print("\nTest completed.")