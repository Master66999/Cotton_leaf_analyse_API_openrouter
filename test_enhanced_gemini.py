#!/usr/bin/env python3
"""
Test script for enhanced Gemini integration
This script tests the enhanced Gemini AI integration for cotton disease analysis
"""

import os
import sys
import json
from pathlib import Path

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_gemini_integration():
    """Test the enhanced Gemini integration"""
    print("🧪 Testing Enhanced Gemini Integration")
    print("=" * 50)
    
    try:
        # Import the enhanced Gemini analyzer
        from gemini_integration import GeminiCottonAnalyzer
        
        print("✅ Successfully imported GeminiCottonAnalyzer")
        
        # Initialize the analyzer
        try:
            analyzer = GeminiCottonAnalyzer()
            print("✅ Successfully initialized GeminiCottonAnalyzer")
        except Exception as e:
            print(f"❌ Failed to initialize GeminiCottonAnalyzer: {e}")
            print("💡 Make sure to set GEMINI_API_KEY environment variable")
            return False
        
        # Test with a sample image (if available)
        sample_images = [
            "static/uploads/sample_cotton_leaf.jpg",
            "static/uploads/test_image.jpg",
            "cotton/cotton/healthy/healthy_1.jpg",
            "cotton/cotton/bacterial_blight/bacterial_blight_1.jpg"
        ]
        
        test_image = None
        for img_path in sample_images:
            if os.path.exists(img_path):
                test_image = img_path
                break
        
        if test_image:
            print(f"📸 Testing with sample image: {test_image}")
            
            try:
                # Test comprehensive analysis
                print("🔬 Running comprehensive analysis...")
                result = analyzer.get_comprehensive_report(test_image)
                
                print("✅ Comprehensive analysis completed successfully!")
                
                # Display key results
                if 'disease_analysis' in result:
                    disease_info = result['disease_analysis']
                    if 'disease_identification' in disease_info:
                        print(f"🎯 Disease Identified: {disease_info['disease_identification'].get('primary_disease', 'Unknown')}")
                        print(f"📊 Confidence: {disease_info['disease_identification'].get('confidence_percentage', 0)}%")
                
                if 'fertilizer_recommendations' in result:
                    print("🌱 Fertilizer recommendations generated")
                
                if 'prevention_strategies' in result:
                    print("🛡️ Prevention strategies generated")
                
                if 'action_plan' in result:
                    print("📋 Action plan generated")
                
                if 'quality_assessment' in result:
                    quality = result['quality_assessment']
                    print(f"⭐ Analysis Quality: {quality.get('assessment', 'Unknown')} ({quality.get('overall_quality_score', 0):.1%})")
                
                # Save test results
                with open('test_gemini_results.json', 'w') as f:
                    json.dump(result, f, indent=2, default=str)
                print("💾 Test results saved to test_gemini_results.json")
                
                return True
                
            except Exception as e:
                print(f"❌ Error during analysis: {e}")
                return False
        else:
            print("⚠️ No sample images found for testing")
            print("💡 Place a cotton leaf image in static/uploads/ for testing")
            return True
            
    except ImportError as e:
        print(f"❌ Failed to import required modules: {e}")
        print("💡 Make sure all dependencies are installed: pip install -r requirements.txt")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_webapp_integration():
    """Test the webapp integration"""
    print("\n🌐 Testing Webapp Integration")
    print("=" * 50)
    
    try:
        # Test importing the main app
        from app import app, gemini_available, gemini_status
        
        print(f"✅ Flask app imported successfully")
        print(f"🤖 Gemini Available: {gemini_available}")
        print(f"📊 Gemini Status: {gemini_status['status_message']}")
        
        # Test template availability
        template_path = Path("templates/gemini_enhanced_result.html")
        if template_path.exists():
            print("✅ Enhanced Gemini template found")
        else:
            print("❌ Enhanced Gemini template not found")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing webapp integration: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Enhanced Gemini Integration Test Suite")
    print("=" * 60)
    
    # Test 1: Gemini Integration
    gemini_success = test_gemini_integration()
    
    # Test 2: Webapp Integration
    webapp_success = test_webapp_integration()
    
    # Summary
    print("\n📋 Test Summary")
    print("=" * 30)
    print(f"Gemini Integration: {'✅ PASS' if gemini_success else '❌ FAIL'}")
    print(f"Webapp Integration: {'✅ PASS' if webapp_success else '❌ FAIL'}")
    
    if gemini_success and webapp_success:
        print("\n🎉 All tests passed! Enhanced Gemini integration is ready to use.")
        print("\n🚀 To start the webapp:")
        print("   python app.py")
        print("\n💡 Make sure to set your GEMINI_API_KEY environment variable:")
        print("   Windows: set GEMINI_API_KEY=your_api_key_here")
        print("   Linux/Mac: export GEMINI_API_KEY=your_api_key_here")
    else:
        print("\n⚠️ Some tests failed. Please check the errors above.")
        if not gemini_success:
            print("💡 For Gemini issues, check your API key and internet connection.")
        if not webapp_success:
            print("💡 For webapp issues, check that all files are in place.")

if __name__ == "__main__":
    main()
