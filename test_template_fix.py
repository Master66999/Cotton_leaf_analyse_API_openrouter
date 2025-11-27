#!/usr/bin/env python3
"""
Test script to verify the template fix for the 'detailed_description' error
"""

import json
from jinja2 import Environment, FileSystemLoader
import os

# Test data structure that mimics what the app would send to the template
test_result = {
    'image_path': '/static/uploads/test.jpg',
    'enhanced_image_path': '/static/uploads/test_enhanced.jpg',
    'predicted_class': 'bacterial_blight',
    'confidence': 95.5,
    'detection_boxes': 3,
    'analysis': {},
    'disease_analysis': {
        'disease_identification': {
            'primary_disease': 'bacterial_blight',
            'scientific_name': 'Xanthomonas citri pv. malvacearum',
            'confidence_percentage': 95.5,
            'secondary_possibilities': [],
            'reasoning': 'Characteristic water-soaked lesions with yellow halos observed'
        },
        'detailed_description': {
            'disease_overview': 'Bacterial blight is a serious disease affecting cotton plants.',
            'causal_agent': 'Xanthomonas citri pv. malvacearum',
            'transmission_method': 'Wind-driven rain, contaminated tools',
            'host_range': 'Cotton and related Malvaceae family plants'
        },
        'visual_symptoms': {
            'observed_symptoms': ['Water-soaked lesions', 'Yellow halos', 'Leaf drop'],
            'affected_areas': ['Leaf margins', 'Interveinal areas'],
            'severity_level': 'moderate',
            'disease_progression': 'intermediate'
        }
    },
    'fertilizer_recommendations': {},
    'prevention_strategies': {},
    'action_plan': {},
    'executive_summary': {},
    'quality_assessment': {},
    'gemini_enhanced': True
}

def test_template_rendering():
    """Test that the template renders without errors"""
    try:
        # Set up Jinja2 environment
        template_dir = os.path.join(os.path.dirname(__file__), 'templates')
        env = Environment(loader=FileSystemLoader(template_dir))
        
        # Load the template
        template = env.get_template('gemini_enhanced_result.html')
        
        # Try to render the template
        rendered = template.render(result=test_result)
        print("✅ Template rendered successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Template rendering failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_edge_cases():
    """Test edge cases where detailed_description might be missing or have different structures"""
    
    # Test case 1: detailed_description is missing
    test_result_missing = test_result.copy()
    test_result_missing['disease_analysis'] = test_result['disease_analysis'].copy()
    del test_result_missing['disease_analysis']['detailed_description']
    
    # Test case 2: detailed_description is a string instead of dict
    test_result_string = test_result.copy()
    test_result_string['disease_analysis'] = test_result['disease_analysis'].copy()
    test_result_string['disease_analysis']['detailed_description'] = "Bacterial blight description as string"
    
    # Test case 3: detailed_description is None
    test_result_none = test_result.copy()
    test_result_none['disease_analysis'] = test_result['disease_analysis'].copy()
    test_result_none['disease_analysis']['detailed_description'] = None
    
    test_cases = [
        ("Missing detailed_description", test_result_missing),
        ("String detailed_description", test_result_string),
        ("None detailed_description", test_result_none)
    ]
    
    all_passed = True
    for case_name, test_data in test_cases:
        try:
            template_dir = os.path.join(os.path.dirname(__file__), 'templates')
            env = Environment(loader=FileSystemLoader(template_dir))
            template = env.get_template('gemini_enhanced_result.html')
            rendered = template.render(result=test_data)
            print(f"✅ {case_name} test passed!")
        except Exception as e:
            print(f"❌ {case_name} test failed: {e}")
            all_passed = False
    
    return all_passed

if __name__ == "__main__":
    print("Testing template fix for 'detailed_description' error...")
    print("=" * 50)
    
    # Test normal case
    normal_test = test_template_rendering()
    
    print("\nTesting edge cases...")
    print("-" * 30)
    edge_test = test_edge_cases()
    
    print("\n" + "=" * 50)
    if normal_test and edge_test:
        print("🎉 All tests passed! The template fix is working correctly.")
    else:
        print("❌ Some tests failed. Please check the implementation.")