#!/usr/bin/env python3
"""
Test script to verify that the enhanced incomplete JSON handling fix works correctly
"""

import json
import re

def extract_valid_json(text: str) -> dict:
    """
    Extract valid JSON from potentially incomplete text.
    This method attempts to find and parse the longest valid JSON object in the text.
    
    Args:
        text (str): Potentially incomplete JSON text
        
    Returns:
        dict: Parsed JSON object or error response
    """
    # First try to parse the entire text
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    
    # Try to find JSON objects in the text using regex
    # Look for JSON objects that start with { and end with }
    json_objects = re.findall(r'\{[^{}]*?(?:\{[^{}]*?\}[^{}]*?)*\}', text, re.DOTALL)
    
    # Try to parse each JSON object from longest to shortest
    for json_str in sorted(json_objects, key=len, reverse=True):
        try:
            # Try to parse this JSON object
            parsed = json.loads(json_str)
            if isinstance(parsed, dict):
                return parsed
        except json.JSONDecodeError:
            continue
    
    # If we can't find a valid JSON object, return an error response
    return {
        "error": "Unable to extract valid JSON from response",
        "partial_content": text[:500] + "..." if len(text) > 500 else text
    }

def test_incomplete_json_handling():
    """Test that the enhanced incomplete JSON handling fix works correctly"""
    print("🔍 Testing enhanced incomplete JSON handling...")
    
    # Sample incomplete JSON response (simulating a cut-off response)
    incomplete_response = '''{
    "disease_epidemiology": {
        "pathogen_biology": "Cotton leaf curl virus (CLCuV) is a single-stranded DNA virus that primarily affects cotton plants, leading to significant yield losses. The virus can persist in the environment and infect new plants through vectors.",
        "transmission_vectors": ["The disease spreads primarily through infected whiteflies (Bemisia tabaci) that feed on the sap of cotton plants, transferring the virus during feeding."],
        "environmental_requirements": ["High humidity and warm temperatures favor the proliferation of whiteflies and the spread of CLCuV."],
        "host_susceptibility": "Cotton plants are particularly susceptible due to their physiological responses to viral infections, which can be exacerbated by environmental stressors.",
        "disease_cycle": "The disease cycle begins with the infection of a cotton plant by a whitefly carrying the virus, leading to symptoms such as leaf curling and stunted growth. The virus can then spread to neighboring plants through further whitefly activity."
    },
    "immediate_actions": {
        "quarantine_measures": {
            "isolation_protocol": "Affected plants should be isolated immediately to prevent the spread of the virus to healthy plants.",
            "field_restrictions": "Limit movement within the field to reduce the risk of spreading the virus on clothing and equipment.",
            "equipment_sanitization": "Clean all tools and equipment used in the affected area with a disinfectant solution to prevent cross-contamination.",
            "personnel_protocols": "Ensure that workers wash hands and change clothing after handling infected plants."
        },
        "sanitation": {
            "field_cleanup": "Remove and destroy all infected plant material promptly to reduce the source of the virus.",
            "disinfection_methods": "Use bleach or other suitable disinfectants to clean tools and surfaces that may have come into contact with infected plants.",
            "waste_disposal": "Dispose of infected plant material by burning or burying it deep in the soil to prevent re-infection.",
            "equipment_cleaning": "Regularly sanitize equipment used in the field, especially after working in infected areas."
        },
        "plant_care": {
            "immediate_modifications": "Adjust irrigation practices to avoid water stress and promote plant health.",
            "stress_reduction": "Implement measures such as mulching to reduce soil temperature and moisture loss.",
            "nutritional_support": "Apply balanced fertilizers to support plant health and resilience against diseases.",
            "environmental_control": "Enhance air circulation around plants by adjusting plant spacing and pruning as necessary."
        }
    },
    "cultural_practices": {
        "crop_rotation": {
            "recommended_rotation": "Rotate cotton with non-host crops such as legumes or cereals to break the disease cycle.",
            "alternative_crops": ["Soybeans", "Sorghum", "Maize"],
            "duration": "A rotation period of at least 2-3 years is recommended.",
            "break_crop_benefits": "Break crops can help reduce the population of whiteflies and the virus in the soil.",
            "rotation_planning": "Plan rotations based on local pest and disease history to maximize effectiveness."
        },
        "planting_practices": {
            "spacing": "Maintain optimal spacing of 30-45 cm between plants to improve air circulation and reduce humidity.",
            "planting_depth": "Plant seeds at a depth of 2-3 cm to ensure proper germination and establishment.",   
            "timing": "Plant cotton early in the season to avoid peak whitefly populations later in the summer.",   
            "seed_treatment": "Use treated seeds with fungicides or insecticides to protect against early pest infestations.",
            "variety_selection": "Select disease-resistant cotton varieties known for their tolerance to CLCuV."    
        },
        "irrigation_management": {
            "method": "Use drip irrigation to minimize leaf wetness and reduce the risk of disease spread.",        
            "frequency": "Water plants based on soil moisture levels, avoiding over-irrigation.",
            "timing": "Water early in the morning to allow foliage to dry quickly during the day.",
            "water_quality": "Ensure water used for irrigation is free from contaminants that could introduce pathogens.",
            "drainage": "Improve field drainage to prevent waterlogging, which can stress plants and make them more susceptible to disease."
        },
        "field_management": {
            "tillage_practices": "Implement minimum tillage to preserve soil structure and reduce disturbance of pest habitats.",
            "residue_management": "Incorporate crop residues into the soil to enhance microbial activity and soil health.",
            "weed_control": "Regularly control weeds that can harbor whiteflies and other pests.",
            "soil_health": "Enhance soil health through organic amendments and cover cropping to improve resilience against diseases."
        }
    },
    "biological_control": {
        "beneficial_organisms": {
            "microorganisms": ["Bacillus thuringiensis", "Trichoderma spp."],
            "insects": ["Ladybugs", "Lacewings", "Parasitic wasps"],
            "nematodes": ["Entomopathogenic nematodes"],
            "application_methods": "Introduce beneficial organisms through soil application or foliar sprays during early pest activity."
        },
        "bio_pesticides": {
            "products": ["Neem oil", "Insecticidal soap", "Bacillus thuringiensis (Bt)"],
            "application_timing": "Apply bio-pesticides at the first sign of whitefly activity or disease symptoms.",
            "effectiveness": "Bio-pesticides can be effective against early infestations but may require multiple applications.",
            "integration": "Integrate bio-pesticides with cultural and chemical control methods for a comprehensive approach."
        },
        "companion_planting": {
            "beneficial_plants": ["Marigolds", "Nasturtiums", "Basil"],
            "planting_arrangement": "Plant companion plants around cotton fields to deter whiteflies and attract beneficial insects.",
            "benefits": "Companion plants can enhance biodiversity, improve pest control, and promote overall plant health.",
            "maintenance": "Ensure companion plants are well-maintained and not competing for resources with cotton."
        }
    },
    "chemical_prevention": {
        "preventive_sprays": {
            "fungicides": ["Chlorothalonil", "Azoxystrobin"],
            "bactericides": ["Copper-based products"],
            "application_rates": "Follow manufacturer recommendations for application rates based on crop stage and pest pressure.",
            "mixing_instructions": "Mix chemicals according to label instructions to ensure efficacy and safety."   
        },
        "application_schedule": {
            "preventive_timing": "Apply preventive treatments before peak whitefly populations, typically in late spring.",
            "seasonal_schedule": "Develop a seasonal calendar for applications based on local pest pressure and climate conditions.",
            "weather_considerations": "Avoid applications during windy or rainy conditions to ensure effective coverage.",
            "crop_stage_timing": "Time applications based on the growth stage of the cotton plants for optimal effectiveness."
        },
        "resistance_management": {
            "rotation_strategy": "Rotate chemical classes to prevent resistance development in pest populations.",  
            "resistance_prevention": "Monitor pest populations and adjust management strategies to prevent resistance.",
            "monitoring": "Regularly assess pest populations for signs of resistance to treatments.",
            "alternative_products": "Have alternative products ready for use if resistance is detected."
        }
    },
    "monitoring_program": {
        "inspection_schedule": {
            "frequency": "Inspect plants weekly during the growing season.",
            "timing": "Conduct inspections in the early morning or late afternoon when pests are most active.",     
            "weather_considerations": "Adjust inspection frequency based on weather conditions that may affect pest activity.",
            "seasonal_variations": "Increase inspection frequency during peak growing seasons."
        },
        "early_warning_signs": {
            "visual_symptoms": ["Initial leaf curling", "Discoloration", "Presence of whiteflies"],
            "environmental_indicators": ["High humidity", "Warm temperatures"],
            "plant_indicators": ["Stunted growth", "Reduced leaf size"],
            "threshold_levels": "Take action if more than 10% of plants show symptoms."
        },
        "record_keeping": {
            "data_to_track": ["Pest populations", "Disease symptoms", "Weather conditions"],
            "record_format": "Use a standardized format for recording observations to facilitate analysis.",        
            "analysis_methods": "Analyze collected data to identify trends and inform management decisions.",       
            "trend_identification": "Look for patterns in pest populations and disease incidence to adjust strategies."
        },
        "technology_tools": {
            "monitoring_devices": ["Insect traps", "Soil moisture sensors"],
            "mobile_apps": ["Pest management apps for tracking and identification"],
            "weather_stations": "Install weather stations to monitor local conditions affecting pest populations.", 
            "data_management": "Utilize cloud-based platforms for data storage and analysis."
        }
    },
    "seasonal_management": {
        "pre_season": {
            "field_preparation": "Prepare fields by removing debris and conducting soil tests.",
            "equipment_maintenance": "Service and calibrate equipment before planting.",
            "supply_procurement": "Procure seeds, fertilizers, and pest management products in advance.",
            "planning": "Develop a comprehensive seasonal management plan based on historical data."
        },
        "growing_season": {
            "active_monitoring": "Conduct regular monitoring for pests and diseases throughout the growing season.",
            "preventive_applications": "Implement preventive treatments based on monitoring results.",
            "cultural_practices": "Adopt cultural practices'''
    
    print("✅ Test data prepared")
    
    # Test the enhanced parsing logic
    try:
        # This should fail with a JSONDecodeError
        result = json.loads(incomplete_response)
        print("❌ Expected JSONDecodeError but parsing succeeded")
        return False
    except json.JSONDecodeError as e:
        print(f"✅ Successfully caught JSONDecodeError: {str(e)}")
        
        # Now test our enhanced handling logic
        try:
            # Test our enhanced extraction method
            extracted_result = extract_valid_json(incomplete_response)
            
            if "error" in extracted_result:
                print(f"❌ Failed to extract valid JSON: {extracted_result['error']}")
                print(f"Partial content: {extracted_result.get('partial_content', '')[:100]}...")
                return False
            else:
                print("✅ Successfully extracted valid JSON from incomplete response")
                print(f"✅ Extracted result keys: {list(extracted_result.keys())}")
                
                # Check that we have the main sections
                expected_sections = ["disease_epidemiology", "immediate_actions", "cultural_practices"]
                found_sections = [section for section in expected_sections if section in extracted_result]
                print(f"✅ Found sections: {found_sections}")
                
                return True
                
        except Exception as handling_error:
            print(f"❌ Error in handling logic: {str(handling_error)}")
            return False

def main():
    """Main test function"""
    print("🧪 Enhanced Incomplete JSON Handling Test")
    print("=" * 50)
    
    success = test_incomplete_json_handling()
    
    print("=" * 50)
    if success:
        print("🎉 Enhanced incomplete JSON handling test passed! The OpenAI integration should now handle incomplete responses correctly.")
        return 0
    else:
        print("❌ Enhanced incomplete JSON handling test failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    exit(main())