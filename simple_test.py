#!/usr/bin/env python3
import json
from llm_enhanced_analyzer import EnhancedLLMAnalyzer

# Test the analyzer
analyzer = EnhancedLLMAnalyzer()
print("Analyzer created successfully")
print(f"Model: {analyzer.model}")
print(f"Tokenizer: {analyzer.tokenizer}")
print(f"Processor: {analyzer.processor}")

# Test data with markdown code blocks
test_data = '''```json
{
    "test": "value"
}
```'''

print("Original data:")
print(repr(test_data))

# Remove markdown code blocks
content = test_data
if content.startswith("```json"):
    content = content[7:]  # Remove ```json
if content.startswith("```"):
    content = content[3:]  # Remove ```
if content.endswith("```"):
    content = content[:-3]  # Remove ```

print("After removing markdown:")
print(repr(content))

# Parse JSON
result = json.loads(content)
print("Parsed result:")
print(result)