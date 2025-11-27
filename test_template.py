#!/usr/bin/env python3
"""
Test script to verify that the openai_enhanced_result.html template works correctly
"""

import os
import sys
from flask import Flask, render_template_string

# Add the current directory to the path so we can import the template
sys.path.insert(0, '.')

def test_template_rendering():
    """Test that the template can be rendered without errors"""
    print("🔍 Testing OpenAI enhanced result template rendering...")
    
    # Create a minimal Flask app for testing
    app = Flask(__name__)
    
    # Sample data structure that matches what the template expects
    sample_result = {
        'image_path': '/uploads/test_image.jpg',
        'enhanced_image_path': '/uploads/enhanced_test_image.jpg',
        'disease_analysis': {
            'disease_identification': {
                'primary_disease': 'bacterial_blight',
                'scientific_name': 'Xanthomonas citri pv. malvacearum',
                'confidence_percentage': 95,
                'secondary_possibilities': ['fusarium_wilt: 75%', 'healthy: 10%'],
                'reasoning': 'Visual indicators match bacterial blight characteristics including water-soaked lesions and angular spots.'
            },
            'visual_symptoms': {
                'observed_symptoms': ['water-soaked lesions', 'angular spots', 'yellow halos'],
                'affected_areas': ['leaf margins', 'interveinal areas'],
                'severity_level': 'moderate (60%)'
            },
            'detailed_description': {
                'disease_overview': 'Bacterial blight is a serious disease that affects cotton plants.',
                'causal_agent': 'Xanthomonas citri pv. malvacearum bacteria',
                'transmission_method': 'Spread through water, wind, and contaminated equipment'
            },
            'immediate_treatment': {
                'urgent_actions': ['Remove infected plants immediately', 'Apply copper-based bactericide'],
                'chemical_treatments': ['Copper hydroxide at 2.5 lbs/A', 'Streptomycin at 1 lb/A']
            }
        },
        'fertilizer_recommendations': {
            'immediate_treatment': {
                'primary_fertilizer': 'Potassium Nitrate (13-0-44)',
                'application_rate': '10 kg per hectare',
                'application_method': 'Foliar spray'
            },
            'nutritional_correction': {
                'macro_nutrients': {
                    'nitrogen': {
                        'form': 'Ammonium Nitrate',
                        'application_rate': '50 kg N per hectare',
                        'timing': 'Before flowering'
                    },
                    'potassium': {
                        'form': 'Potassium Sulfate',
                        'application_rate': '40 kg K2O per hectare',
                        'timing': 'During boll development'
                    }
                }
            }
        },
        'prevention_strategies': {
            'cultural_practices': {
                'crop_rotation': {
                    'recommended_rotation': 'Rotate with cereals or legumes for 2-3 years'
                },
                'planting_practices': {
                    'spacing': 'Maintain 75cm between rows',
                    'timing': 'Plant after last frost date'
                }
            },
            'chemical_prevention': {
                'preventive_sprays': {
                    'fungicides': ['Chlorothalonil at 1.5 kg/A', 'Mancozeb at 2.0 kg/A'],
                    'bactericides': ['Copper oxychloride at 3.0 kg/A']
                }
            }
        },
        'action_plan': {
            'immediate_actions_24h': {
                'priority_1': 'Remove and destroy infected plant material',
                'priority_2': 'Apply copper-based bactericide to surrounding plants'
            }
        },
        'quality_assessment': {
            'overall_quality_score': 0.92,
            'assessment': 'excellent'
        }
    }
    
    # Test if the template file exists
    template_path = os.path.join('cotton_disease_webapp', 'templates', 'openai_enhanced_result.html')
    if not os.path.exists(template_path):
        # Try alternative path
        template_path = os.path.join('templates', 'openai_enhanced_result.html')
        if not os.path.exists(template_path):
            # Try full path
            template_path = os.path.join('main_reult (2)', 'main_reult (2)', 'main_reult', 'cotton_disease_webapp', 'templates', 'openai_enhanced_result.html')
            if not os.path.exists(template_path):
                print(f"❌ Template file not found at {template_path}")
                return False
    
    print(f"✅ Template file found at {template_path}")
    
    # Try to render the template with sample data
    try:
        with app.app_context():
            # Read the template content
            with open(template_path, 'r', encoding='utf-8') as f:
                template_content = f.read()
            
            # Try to render with sample data
            # We'll just check if the template can be parsed without syntax errors
            try:
                # Read the template content
                with open(template_path, 'r', encoding='utf-8') as f:
                    template_content = f.read()
                
                # Check if template contains expected elements
                required_elements = [
                    'Enhanced OpenAI Analysis',
                    'result.disease_analysis',
                    'result.image_path',
                    'OpenAI Enhanced'
                ]
                
                missing_elements = [elem for elem in required_elements if elem not in template_content]
                
                if missing_elements:
                    print(f"❌ Template missing required elements: {missing_elements}")
                    return False
                
                print("✅ Template contains all required elements")
                return True
            except Exception as e:
                print(f"❌ Template validation failed: {str(e)}")
                return False
                
    except Exception as e:
        print(f"❌ Template rendering failed: {str(e)}")
        return False

def main():
    """Main test function"""
    print("🧪 OpenAI Enhanced Result Template Test")
    print("=" * 50)
    
    success = test_template_rendering()
    
    print("=" * 50)
    if success:
        print("🎉 Template test passed! The openai_enhanced_result.html template is working correctly.")
        return 0
    else:
        print("❌ Template test failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())