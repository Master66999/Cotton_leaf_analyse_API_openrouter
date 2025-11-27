"""
Demo script to test the fixed templates with sample data
This shows how the Disease Description, Recovery Plan, and Prevention Strategies will display
"""

from flask import Flask, render_template
import json

app = Flask(__name__)

# Sample result data that matches both old and new structures
sample_result_with_gemini = {
    "success": True,
    "analysis_method": "Gemini AI (Higher Confidence)",
    "predicted_class": "bacterial_blight",
    "confidence": 94.2,
    "detection_boxes": 2,
    "image_path": "static/uploads/sample_leaf.jpg",
    "enhanced_image_path": "static/uploads/sample_leaf_enhanced.jpg",
    "gemini_enabled": True,
    "analysis": {
        "analysis_type": "Gemini AI Enhanced",
        "disease_name": "Bacterial Blight",
        "description": "Bacterial blight is a serious disease caused by Xanthomonas citri pv. malvacearum. AI analysis shows water-soaked lesions with angular patterns typical of bacterial infection.",
        "symptoms": [
            "Water-soaked spots on leaves",
            "Angular lesions with yellow halos",
            "Leaf wilting and dropping",
            "Brown necrotic areas"
        ],
        "recovery": [
            "Remove and destroy infected plant parts immediately",
            "Apply copper-based bactericides as preventive measure",
            "Ensure proper spacing between plants for air circulation",
            "Avoid overhead irrigation to reduce moisture",
            "Rotate crops with non-host plants next season"
        ],
        "recovery_suggestions": [
            "Remove and destroy infected plant parts immediately",
            "Apply copper-based bactericides as preventive measure",
            "Ensure proper spacing between plants for air circulation",
            "Avoid overhead irrigation to reduce moisture",
            "Rotate crops with non-host plants next season"
        ],
        "prevention": [
            "Use disease-free seeds for planting",
            "Practice 3-year crop rotation cycle",
            "Maintain field sanitation throughout season",
            "Apply preventive copper sprays during humid periods",
            "Monitor plants weekly for early symptoms",
            "Install proper drainage systems"
        ],
        "prevention_methods": [
            "Use disease-free seeds for planting",
            "Practice 3-year crop rotation cycle",
            "Maintain field sanitation throughout season",
            "Apply preventive copper sprays during humid periods",
            "Monitor plants weekly for early symptoms",
            "Install proper drainage systems"
        ],
        "fertilizer_recommendation": {
            "name": "AI-Enhanced Bacterial Blight Treatment",
            "primary": "Copper-based fungicides (0.5% copper sulfate solution)",
            "secondary": "Potassium nitrate to boost plant immunity",
            "application": "Foliar spray every 10-14 days during outbreak",
            "quantity": "2-3 kg per hectare for foliar application",
            "timing": "Early morning or late evening application",
            "precautions": "Avoid application during flowering stage",
            "gemini_analysis": {
                "immediate_treatment": {
                    "primary_fertilizer": "Copper sulfate solution with organic amendments",
                    "application_method": "Targeted foliar spray with soil drench",
                    "application_rate": "2-3 kg per hectare",
                    "timing": "Apply within 24-48 hours of diagnosis",
                    "frequency": "Every 10-14 days until symptoms subside"
                },
                "nutritional_correction": {
                    "macro_nutrients": {
                        "nitrogen": "Reduce nitrogen to prevent lush growth",
                        "phosphorus": "Maintain steady phosphorus for root health",
                        "potassium": "Increase potassium for disease resistance"
                    },
                    "micro_nutrients": {
                        "recommended": ["Zinc", "Copper", "Manganese"],
                        "deficiency_signs": ["Yellowing between veins", "Stunted growth"]
                    }
                },
                "precautions": [
                    "Do not apply during rainfall",
                    "Wear protective equipment during application",
                    "Test on small area first"
                ]
            }
        },
        "crop_information": {
            "identified_crop": "cotton",
            "confidence": 0.96,
            "information": {
                "scientific_name": "Gossypium hirsutum",
                "common_varieties": [
                    "Upland Cotton",
                    "Pima Cotton", 
                    "Cotton Hybrid Varieties"
                ],
                "growth_stages": [
                    "Germination",
                    "Seedling", 
                    "Vegetative",
                    "Flowering",
                    "Boll Development",
                    "Maturity"
                ],
                "optimal_conditions": {
                    "temperature": "20-30°C",
                    "rainfall": "500-1000 mm annually",
                    "soil": "Well-drained, fertile soils with pH 6.0-7.5"
                }
            },
            "gemini_analysis": {
                "crop_variety": "Upland Cotton",
                "growth_stage": "Vegetative Stage",
                "overall_health": "Poor - Disease Present",
                "stress_indicators": ["Leaf discoloration", "Wilting symptoms"]
            }
        },
        "prevention_strategies": {
            "implementation_timeline": {
                "immediate": [
                    "Isolate affected plants",
                    "Apply emergency treatment",
                    "Increase monitoring frequency"
                ],
                "week_1": [
                    "Begin copper sulfate treatment regimen",
                    "Improve air circulation around plants",
                    "Remove infected debris"
                ],
                "long_term": [
                    "Plan crop rotation for next season",
                    "Upgrade irrigation system",
                    "Implement integrated pest management"
                ]
            }
        },
        "gemini_report": {
            "image_analysis": {
                "disease_identification": {
                    "primary_disease": "bacterial_blight",
                    "confidence_percentage": 94,
                    "reasoning": "AI detected angular water-soaked lesions characteristic of bacterial infection"
                },
                "visual_symptoms": {
                    "observed_symptoms": [
                        "Angular water-soaked lesions",
                        "Yellow halos around spots", 
                        "Necrotic tissue formation"
                    ],
                    "severity_level": "moderate",
                    "affected_areas": ["Leaf margins", "Central leaf area"]
                }
            }
        }
    }
}

# Sample result data without Gemini (fallback mode)
sample_result_fallback = {
    "success": True,
    "analysis_method": "CNN Only", 
    "predicted_class": "curl_virus",
    "confidence": 87.5,
    "detection_boxes": 1,
    "image_path": "static/uploads/sample_leaf2.jpg",
    "enhanced_image_path": "static/uploads/sample_leaf2_enhanced.jpg",
    "gemini_enabled": False,
    "analysis": {
        "analysis_type": "Standard Database + LLM",
        "disease_name": "Cotton Leaf Curl Virus",
        "description": "Cotton leaf curl virus is a geminivirus transmitted by whiteflies causing upward leaf curling and thickening.",
        "symptoms": [
            "Upward leaf curling",
            "Leaf thickening and crinkled appearance", 
            "Stunted plant growth",
            "Reduced boll formation"
        ],
        "recovery": [
            "Control whitefly populations with targeted insecticides",
            "Remove and destroy infected plants to prevent spread",
            "Use reflective mulches to repel whitefly vectors",
            "Apply virus-resistant varieties when replanting"
        ],
        "recovery_suggestions": [
            "Control whitefly populations with targeted insecticides",
            "Remove and destroy infected plants to prevent spread",
            "Use reflective mulches to repel whitefly vectors",
            "Apply virus-resistant varieties when replanting"
        ],
        "prevention": [
            "Plant virus-resistant cotton varieties",
            "Implement whitefly monitoring and control program",
            "Use certified disease-free seeds",
            "Maintain field sanitation practices"
        ],
        "prevention_methods": [
            "Plant virus-resistant cotton varieties",
            "Implement whitefly monitoring and control program",
            "Use certified disease-free seeds",
            "Maintain field sanitation practices"
        ],
        "fertilizer_recommendation": {
            "name": "Curl Virus Management Protocol",
            "primary": "Neem cake (500 kg per hectare) + Trichoderma application",
            "secondary": "Zinc sulfate (2% solution) for foliar spray",
            "application": "Soil application combined with foliar spray treatment",
            "quantity": "Soil: 5 kg per hectare, Foliar: 2 kg per hectare",
            "timing": "Pre-planting and during early growth stages",
            "precautions": "Combine with comprehensive whitefly control measures"
        },
        "crop_information": {
            "identified_crop": "cotton",
            "confidence": 0.89,
            "information": {
                "scientific_name": "Gossypium hirsutum",
                "common_varieties": [
                    "Upland Cotton",
                    "Pima Cotton"
                ],
                "growth_stages": [
                    "Germination",
                    "Seedling",
                    "Vegetative", 
                    "Flowering",
                    "Boll Development",
                    "Maturity"
                ],
                "optimal_conditions": {
                    "temperature": "20-30°C",
                    "rainfall": "500-1000 mm annually",
                    "soil": "Well-drained, fertile soils"
                }
            }
        }
    }
}

@app.route('/')
def index():
    return '''
    <h1>Cotton Disease Webapp - Template Fix Demo</h1>
    <p>This demo shows how the fixed templates handle both Gemini AI and fallback data:</p>
    <ul>
        <li><a href="/demo/gemini">Demo with Gemini AI Enhanced Data</a></li>
        <li><a href="/demo/fallback">Demo with Fallback Data (No Gemini)</a></li>
        <li><a href="/demo/advanced-gemini">Advanced Template with Gemini Data</a></li>
        <li><a href="/demo/advanced-fallback">Advanced Template with Fallback Data</a></li>
    </ul>
    <p><strong>Key Fixes Applied:</strong></p>
    <ul>
        <li>✅ Disease Description now displays correctly</li>
        <li>✅ Recovery Plan shows all steps properly</li>
        <li>✅ Prevention Strategies display comprehensively</li>
        <li>✅ Fertilizer recommendations work with both data structures</li>
        <li>✅ Crop information handles missing data gracefully</li>
        <li>✅ Templates provide fallback content when data is unavailable</li>
    </ul>
    '''

@app.route('/demo/gemini')
def demo_gemini():
    """Demo with Gemini-enhanced data"""
    return render_template('result.html', result=sample_result_with_gemini)

@app.route('/demo/fallback') 
def demo_fallback():
    """Demo with fallback data (no Gemini)"""
    return render_template('result.html', result=sample_result_fallback)

@app.route('/demo/advanced-gemini')
def demo_advanced_gemini():
    """Demo advanced template with Gemini data"""
    return render_template('advanced_result.html', result=sample_result_with_gemini)

@app.route('/demo/advanced-fallback')
def demo_advanced_fallback():
    """Demo advanced template with fallback data"""
    return render_template('advanced_result.html', result=sample_result_fallback)

if __name__ == '__main__':
    print("🎭 Template Fix Demo Server")
    print("=" * 50)
    print("This demo shows how the templates now handle:")
    print("✅ Disease Description")
    print("✅ Recovery Plans") 
    print("✅ Prevention Strategies")
    print("✅ Both Gemini AI and fallback data")
    print("")
    print("Visit: http://localhost:5001")
    print("=" * 50)
    
    app.run(debug=True, port=5001)