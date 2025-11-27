"""
Test script for the Cotton Leaf Disease Analysis Web API
"""

import requests
import json

def test_api():
    """Test the API endpoints"""
    base_url = "http://localhost:5000"
    
    print("Testing Cotton Leaf Disease Analysis API")
    print("=" * 50)
    
    # Test main page
    try:
        response = requests.get(base_url)
        print(f"Main page status: {response.status_code}")
        if response.status_code == 200:
            print("✅ Main page accessible")
        else:
            print("❌ Main page not accessible")
    except Exception as e:
        print(f"❌ Error accessing main page: {e}")
    
    # Test API endpoint info
    print("\nAPI Information:")
    print("- GET / : Main upload page")
    print("- POST /upload : Handle image upload and analysis")
    print("- POST /api/analyze : REST API for image analysis")
    
    print("\nTo test with an actual image:")
    print("1. Open your browser and go to http://localhost:5000")
    print("2. Upload a cotton leaf image")
    print("3. View the detailed analysis results")

if __name__ == "__main__":
    test_api()