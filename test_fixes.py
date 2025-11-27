#!/usr/bin/env python3
"""
Test script to verify that the fixes for Gemini initialization work correctly
"""

import os
import sys
import traceback

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_module_initialization():
    """Test that modules can be imported without hanging"""
    print("🧪 Testing module initialization...")
    
    try:
        print("🔍 Testing CottonDiseaseAnalyzer import...")
        from cotton_disease_analyzer import CottonDiseaseAnalyzer
        print("✅ CottonDiseaseAnalyzer imported successfully")
        
        print("🔍 Testing CropIdentifier import...")
        from crop_identifier import CropIdentifier
        print("✅ CropIdentifier imported successfully")
        
        print("🔍 Testing FertilizerRecommender import...")
        from fertilizer_recommender import FertilizerRecommender
        print("✅ FertilizerRecommender imported successfully")
        
        print("🔍 Testing PreventionStrategiesManager import...")
        from prevention_strategies import PreventionStrategiesManager
        print("✅ PreventionStrategiesManager imported successfully")
        
        print("🔍 Testing GeminiCottonAnalyzer import...")
        from gemini_integration import GeminiCottonAnalyzer
        print("✅ GeminiCottonAnalyzer imported successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Module import failed: {e}")
        traceback.print_exc()
        return False

def test_gemini_initialization():
    """Test that Gemini can be initialized without hanging"""
    print("\n🧪 Testing Gemini initialization...")
    
    try:
        from gemini_integration import GeminiCottonAnalyzer
        print("🔍 Creating GeminiCottonAnalyzer instance...")
        analyzer = GeminiCottonAnalyzer()
        print(f"✅ GeminiCottonAnalyzer created successfully")
        print(f"📊 Model status: {analyzer.model_name}")
        
        return True
        
    except Exception as e:
        print(f"❌ Gemini initialization failed: {e}")
        traceback.print_exc()
        return False

def test_component_initialization():
    """Test that components can be initialized without hanging"""
    print("\n🧪 Testing component initialization...")
    
    try:
        print("🔍 Creating CottonDiseaseAnalyzer instance...")
        from cotton_disease_analyzer import CottonDiseaseAnalyzer
        analyzer = CottonDiseaseAnalyzer()
        print("✅ CottonDiseaseAnalyzer created successfully")
        
        print("🔍 Creating CropIdentifier instance...")
        from crop_identifier import CropIdentifier
        crop_identifier = CropIdentifier()
        print("✅ CropIdentifier created successfully")
        
        print("🔍 Creating FertilizerRecommender instance...")
        from fertilizer_recommender import FertilizerRecommender
        fertilizer_recommender = FertilizerRecommender()
        print("✅ FertilizerRecommender created successfully")
        
        print("🔍 Creating PreventionStrategiesManager instance...")
        from prevention_strategies import PreventionStrategiesManager
        prevention_manager = PreventionStrategiesManager()
        print("✅ PreventionStrategiesManager created successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Component initialization failed: {e}")
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("=" * 60)
    print("🔧 Testing Fixes for Gemini Initialization Issues")
    print("=" * 60)
    
    # Test module imports
    if not test_module_initialization():
        print("❌ Module import tests failed")
        return False
    
    # Test Gemini initialization
    if not test_gemini_initialization():
        print("❌ Gemini initialization tests failed")
        return False
    
    # Test component initialization
    if not test_component_initialization():
        print("❌ Component initialization tests failed")
        return False
    
    print("\n" + "=" * 60)
    print("🎉 All tests passed! The fixes are working correctly.")
    print("=" * 60)
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)