#!/usr/bin/env python3
"""
Cotton Leaf Disease Analyzer - Web Application
Flask web application for cotton disease analysis with AI-powered insights
"""

from flask import Flask, render_template, request, jsonify, Response, send_from_directory, flash, redirect, url_for
import os
import json
import base64
from io import BytesIO
from fpdf import FPDF
from fpdf.enums import XPos, YPos

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Import analyzer components
from cotton_disease_analyzer import CottonDiseaseAnalyzer
from openai_integration import OpenAICottonAnalyzer

# Global analyzer instance
analyzer = None

def initialize_analyzer():
    """Initialize the cotton disease analyzer"""
    global analyzer
    try:
        analyzer = CottonDiseaseAnalyzer()
        print("✅ Cotton Disease Analyzer initialized successfully")
    except Exception as e:
        print(f"❌ Failed to initialize analyzer: {e}")
        analyzer = None

# Initialize analyzer on startup
initialize_analyzer()

@app.route('/')
def index():
    """Render the main upload page"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and analysis"""
    try:
        if 'file' not in request.files:
            flash('No file provided')
            return redirect(url_for('index'))
        
        file = request.files['file']
        if file.filename == '':
            flash('No file selected')
            return redirect(url_for('index'))
        
        # Save uploaded file
        upload_folder = 'uploads'
        if not os.path.exists(upload_folder):
            os.makedirs(upload_folder)
        
        file_path = os.path.join(upload_folder, file.filename)
        file.save(file_path)
        
        # Analyze the image
        if analyzer is None:
            initialize_analyzer()
        
        if analyzer is None:
            flash('Analyzer not available')
            return redirect(url_for('index'))
        
        # Perform analysis
        result = analyzer.analyze_image(file_path)
        
        # Add file path to result for display
        result['image_path'] = file_path
        
        # Restructure the data to match the template's expectations
        # The template expects data in a format like result.disease_analysis.disease_identification
        structured_result = {
            'image_path': result['image_path'],
            'enhanced_image_path': result.get('enhanced_image_path', ''),
            'disease_analysis': {},
            'fertilizer_recommendations': {},
            'prevention_strategies': {},
            'action_plan': {},
            'quality_assessment': {
                'overall_quality_score': 0.85,  # Default quality score
                'assessment': 'good'
            }
        }
        
        # Extract disease analysis data
        if 'analysis' in result:
            # Check if this is an OpenAI enhanced analysis
            if 'openai_report' in result['analysis']:
                openai_report = result['analysis']['openai_report']
                # Extract disease analysis from the OpenAI report
                if 'disease_analysis' in openai_report:
                    structured_result['disease_analysis'] = openai_report['disease_analysis']
                elif 'image_analysis' in openai_report:
                    structured_result['disease_analysis'] = openai_report['image_analysis']
                
                # Extract action plan from the OpenAI report
                if 'action_plan' in openai_report:
                    structured_result['action_plan'] = openai_report['action_plan']
                    
                # Extract quality assessment from the OpenAI report
                if 'quality_assessment' in openai_report:
                    structured_result['quality_assessment'] = openai_report['quality_assessment']
                
                # Extract fertilizer recommendations and restructure them for the template
                if 'fertilizer_recommendations' in openai_report:
                    fert_rec = openai_report['fertilizer_recommendations']
                    # Restructure fertilizer recommendations to match template expectations
                    structured_result['fertilizer_recommendations'] = {}
                    
                    # Handle immediate treatment section
                    if 'immediate_treatment' in fert_rec:
                        structured_result['fertilizer_recommendations']['immediate_treatment'] = fert_rec['immediate_treatment']
                    elif 'disease_specific_nutrition' in fert_rec:
                        # Create immediate treatment from disease specific nutrition
                        structured_result['fertilizer_recommendations']['immediate_treatment'] = {
                            'primary_fertilizer': fert_rec.get('disease_specific_nutrition', {}).get('recovery_nutrition', 'Balanced fertilizer'),
                            'application_rate': 'Follow manufacturer recommendations',
                            'application_method': 'Soil application around plant base'
                        }
                    
                    # Handle nutritional correction section
                    if 'nutritional_correction' in fert_rec:
                        structured_result['fertilizer_recommendations']['nutritional_correction'] = fert_rec['nutritional_correction']
                    elif 'macro_nutrients' in fert_rec:
                        structured_result['fertilizer_recommendations']['nutritional_correction'] = {
                            'macro_nutrients': fert_rec['macro_nutrients']
                        }
            
            # Extract fertilizer recommendations from fallback analysis
            elif 'fertilizer_recommendation' in result['analysis']:
                fert_rec = result['analysis']['fertilizer_recommendation']
                # Restructure fertilizer recommendations to match template expectations
                structured_result['fertilizer_recommendations'] = {
                    'immediate_treatment': {
                        'primary_fertilizer': fert_rec.get('primary', ''),
                        'application_rate': fert_rec.get('quantity', ''),
                        'application_method': fert_rec.get('application', '')
                    }
                }
            
            # Extract prevention strategies
            if 'prevention_strategies' in result['analysis']:
                structured_result['prevention_strategies'] = result['analysis']['prevention_strategies']
        
        # Render the result template with the structured analysis data
        return render_template('openai_enhanced_result.html', result=structured_result)
        
    except Exception as e:
        print(f"Upload error: {e}")
        flash(f'Error processing image: {str(e)}')
        return redirect(url_for('index'))

@app.route('/uploads/<path:filename>')
def uploaded_file(filename):
    """Serve uploaded files"""
    return send_from_directory('uploads', filename)

@app.route('/enhanced_analysis', methods=['POST'])
def enhanced_analysis():
    """Perform enhanced analysis with OpenAI"""
    try:
        data = request.json
        image_path = data.get('image_path')
        
        if not image_path or not os.path.exists(image_path):
            return jsonify({'error': 'Image not found'}), 400
        
        # Initialize OpenAI analyzer
        try:
            openai_analyzer = OpenAICottonAnalyzer()
            if openai_analyzer.model_name == "unavailable":
                return jsonify({'error': 'OpenAI model not available'}), 500
            
            # Perform enhanced analysis
            result = openai_analyzer.analyze_cotton_disease(image_path)
            
            # Add image path to result
            result['image_path'] = image_path
            
            return jsonify(result)
            
        except Exception as e:
            print(f"OpenAI analysis error: {e}")
            return jsonify({'error': f'OpenAI analysis failed: {str(e)}'}), 500
        
    except Exception as e:
        print(f"Enhanced analysis error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/export_pdf', methods=['POST'])
def export_pdf():
    """Generate PDF report from analysis results"""
    try:
        # Get the result data from the form
        result_data = request.json
        
        # Debug: Print received data
        print("Received data for PDF generation:")
        print(f"Data type: {type(result_data)}")
        if result_data:
            print(f"Keys: {list(result_data.keys()) if isinstance(result_data, dict) else 'Not a dict'}")
            # Print a small part of the data for debugging
            print(f"Sample data: {str(result_data)[:500]}...")
        else:
            print("No data received!")
            result_data = {}  # Ensure we have a dict to work with
            
        # Additional debugging: Check if result_data is valid JSON-serializable data
        if result_data and not isinstance(result_data, dict):
            print(f"WARNING: result_data is not a dict, it's {type(result_data)}")
            
        # Import PDF library
        from fpdf import FPDF
        from fpdf.enums import XPos, YPos
        import base64
        from io import BytesIO
        import os
        
        # Create instance of FPDF class with improved formatting
        pdf = FPDF()
        pdf.set_auto_page_break(auto=True, margin=20)
        pdf.add_page()
        
        # Set margins for better alignment
        pdf.set_margins(left=20, top=20, right=20)
        
        # Calculate available width for content
        page_width = pdf.w - pdf.l_margin - pdf.r_margin
        content_width = page_width - 10  # Additional padding for better alignment
        
        # Colors for better visual appeal
        dark_blue = (26, 115, 232)
        light_blue = (232, 240, 254)
        dark_green = (40, 167, 69)
        dark_red = (220, 53, 69)
        
        # Set font
        pdf.set_font("Helvetica", size=12)
        
        # Add title with better formatting
        pdf.set_font("Helvetica", 'B', 18)
        pdf.set_text_color(*dark_blue)
        pdf.cell(0, 12, "Cotton Leaf Disease Analysis Report", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
        pdf.ln(5)
        
        # Add subtitle
        pdf.set_font("Helvetica", 'I', 10)
        pdf.set_text_color(100, 100, 100)
        pdf.cell(0, 8, "AI-Powered Analysis with OpenAI GPT", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
        pdf.ln(10)
        
        # Reset text color
        pdf.set_text_color(0, 0, 0)
        
        # Debug: Check if we have data
        if not result_data:
            pdf.set_font("Helvetica", size=12)
            pdf.cell(0, 10, "No data available for PDF generation", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(10)
        else:
            # Add image if available
            if result_data.get('image_path'):
                try:
                    image_path = result_data['image_path']
                    # Check if it's a base64 encoded image or a file path
                    if image_path.startswith('data:image'):
                        # Handle base64 encoded image
                        header, encoded = image_path.split(',', 1)
                        image_data = base64.b64decode(encoded)
                        image_file = BytesIO(image_data)
                        # Save temporarily to add to PDF
                        temp_image_path = 'temp_image.jpg'
                        with open(temp_image_path, 'wb') as f:
                            f.write(image_data)
                        # Add image to PDF (resized to fit)
                        pdf.image(temp_image_path, x=pdf.l_margin + 10, y=pdf.get_y(), w=content_width/2, h=60)
                        pdf.ln(65)
                        # Clean up temp file
                        os.remove(temp_image_path)
                    elif os.path.exists(image_path):
                        # Handle file path
                        pdf.image(image_path, x=pdf.l_margin + 10, y=pdf.get_y(), w=content_width/2, h=60)
                        pdf.ln(65)
                except Exception as e:
                    print(f"Warning: Could not add image to PDF: {e}")
                    # Continue without image
            
            # Add disease information
            if result_data.get('disease_analysis') and result_data['disease_analysis'].get('disease_identification'):
                # Section header
                pdf.set_fill_color(*light_blue)
                pdf.set_font("Helvetica", 'B', 14)
                pdf.set_text_color(*dark_blue)
                pdf.cell(content_width, 10, "Disease Identification", new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
                pdf.ln(2)
                
                # Reset text color
                pdf.set_text_color(0, 0, 0)
                pdf.set_font("Helvetica", size=12)
                
                disease_info = result_data['disease_analysis']['disease_identification']
                
                # Primary disease
                pdf.set_font("Helvetica", 'B', 12)
                pdf.cell(40, 8, "Primary Disease:", new_x=XPos.RIGHT, new_y=YPos.TOP)
                pdf.set_font("Helvetica", size=12)
                pdf.cell(content_width - 40, 8, f"{disease_info.get('primary_disease', 'N/A')}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                
                # Scientific name
                pdf.set_font("Helvetica", 'B', 12)
                pdf.cell(40, 8, "Scientific Name:", new_x=XPos.RIGHT, new_y=YPos.TOP)
                pdf.set_font("Helvetica", size=12)
                pdf.cell(content_width - 40, 8, f"{disease_info.get('scientific_name', 'N/A')}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                
                # Confidence
                if disease_info.get('confidence_percentage'):
                    pdf.set_font("Helvetica", 'B', 12)
                    pdf.cell(40, 8, "Confidence:", new_x=XPos.RIGHT, new_y=YPos.TOP)
                    pdf.set_font("Helvetica", size=12)
                    confidence = disease_info['confidence_percentage']
                    pdf.cell(content_width - 40, 8, f"{confidence}%", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                    
                    # Add confidence bar visualization
                    bar_width = (content_width - 50) * (confidence / 100)
                    pdf.set_fill_color(40, 167, 69)  # Green
                    pdf.rect(pdf.l_margin + 50, pdf.get_y(), bar_width, 5, 'F')
                    pdf.ln(8)
                
                pdf.ln(3)
            
            # Add visual symptoms
            if result_data.get('disease_analysis') and result_data['disease_analysis'].get('visual_symptoms'):
                # Section header
                pdf.set_fill_color(248, 249, 250)
                pdf.set_font("Helvetica", 'B', 14)
                pdf.set_text_color(0, 0, 0)
                pdf.cell(content_width, 10, "Visual Symptoms", new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
                pdf.ln(2)
                
                symptoms = result_data['disease_analysis']['visual_symptoms']
                
                # Observed symptoms
                if symptoms.get('observed_symptoms'):
                    pdf.set_font("Helvetica", 'B', 12)
                    pdf.cell(0, 8, "Observed Symptoms:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                    pdf.set_font("Helvetica", size=12)
                    for symptom in symptoms['observed_symptoms']:
                        # Replace Unicode bullet points with ASCII asterisks to avoid font issues
                        symptom_text = f"  * {symptom}"
                        symptom_text = symptom_text.replace("•", "*").replace("·", "*")
                        pdf.multi_cell(content_width, 8, symptom_text)
                    pdf.ln(2)
                
                # Affected areas
                if symptoms.get('affected_areas'):
                    pdf.set_font("Helvetica", 'B', 12)
                    pdf.cell(0, 8, "Affected Areas:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                    pdf.set_font("Helvetica", size=12)
                    for area in symptoms['affected_areas']:
                        # Replace Unicode bullet points with ASCII asterisks to avoid font issues
                        area_text = f"  * {area}"
                        area_text = area_text.replace("•", "*").replace("·", "*")
                        pdf.multi_cell(content_width, 8, area_text)
                    pdf.ln(2)
                
                # Severity level
                if symptoms.get('severity_level'):
                    pdf.set_font("Helvetica", 'B', 12)
                    pdf.cell(40, 8, "Severity Level:", new_x=XPos.RIGHT, new_y=YPos.TOP)
                    pdf.set_font("Helvetica", size=12)
                    pdf.cell(content_width - 40, 8, f"{symptoms['severity_level']}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                    pdf.ln(3)
            
            # Add detailed description
            if result_data.get('disease_analysis') and result_data['disease_analysis'].get('detailed_description'):
                # Section header
                pdf.set_fill_color(248, 249, 250)
                pdf.set_font("Helvetica", 'B', 14)
                pdf.set_text_color(0, 0, 0)
                pdf.cell(content_width, 10, "Detailed Description", new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
                pdf.ln(2)
                
                desc = result_data['disease_analysis']['detailed_description']
                
                # Disease overview
                if desc.get('disease_overview'):
                    pdf.set_font("Helvetica", 'B', 12)
                    pdf.cell(0, 8, "Disease Overview:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                    pdf.set_font("Helvetica", size=12)
                    # Wrap long text to avoid horizontal space issues
                    overview_text = f"{desc['disease_overview']}"
                    # Replace Unicode bullet points with ASCII asterisks
                    overview_text = overview_text.replace("•", "*").replace("·", "*")
                    pdf.multi_cell(content_width, 7, overview_text)
                    pdf.ln(2)
                
                # Causal agent
                if desc.get('causal_agent'):
                    pdf.set_font("Helvetica", 'B', 12)
                    pdf.cell(0, 8, "Causal Agent:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                    pdf.set_font("Helvetica", size=12)
                    # Wrap long text to avoid horizontal space issues
                    causal_text = f"{desc['causal_agent']}"
                    # Replace Unicode bullet points with ASCII asterisks
                    causal_text = causal_text.replace("•", "*").replace("·", "*")
                    pdf.multi_cell(content_width, 7, causal_text)
                    pdf.ln(2)
                
                # Transmission method
                if desc.get('transmission_method'):
                    pdf.set_font("Helvetica", 'B', 12)
                    pdf.cell(0, 8, "Transmission Method:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                    pdf.set_font("Helvetica", size=12)
                    # Wrap long text to avoid horizontal space issues
                    transmission_text = f"{desc['transmission_method']}"
                    # Replace Unicode bullet points with ASCII asterisks
                    transmission_text = transmission_text.replace("•", "*").replace("·", "*")
                    pdf.multi_cell(content_width, 7, transmission_text)
                    pdf.ln(3)
            
            # Add prevention strategies
            if result_data.get('prevention_strategies'):
                # Section header
                pdf.set_fill_color(248, 249, 250)
                pdf.set_font("Helvetica", 'B', 14)
                pdf.set_text_color(0, 0, 0)
                pdf.cell(content_width, 5, "Prevention Strategies", new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
                pdf.ln(2)
                
                # Check for different prevention data structures
                prevention_data = result_data['prevention_strategies']
                # Handle nested openai_analysis structure
                if isinstance(prevention_data, dict) and prevention_data.get('openai_analysis'):
                    prevention_data = prevention_data['openai_analysis']
                
                if isinstance(prevention_data, dict):
                    # Cultural control
                    if prevention_data.get('cultural_control'):
                        pdf.set_font("Helvetica", 'B', 12)
                        pdf.cell(0, 8, "Cultural Control:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                        pdf.set_font("Helvetica", size=12)
                        for practice in prevention_data['cultural_control']:
                            # Replace Unicode bullet points with ASCII asterisks to avoid font issues
                            practice_text = f"  * {practice}"
                            practice_text = practice_text.replace("•", "*").replace("·", "*")
                            pdf.multi_cell(content_width, 7, practice_text)
                        pdf.ln(1)
                    
                    elif prevention_data.get('cultural_practices'):
                        pdf.set_font("Helvetica", 'B', 12)
                        pdf.cell(0, 8, "Cultural Practices:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                        pdf.set_font("Helvetica", size=10)
                        for practice in prevention_data['cultural_practices']:
                            # Replace Unicode bullet points with ASCII asterisks to avoid font issues
                            practice_text = f"  * {practice}"
                            practice_text = practice_text.replace("•", "*").replace("·", "*")
                            pdf.multi_cell(content_width, 5, practice_text)
                        pdf.ln(1)
                    
                    # Chemical prevention
                    if prevention_data.get('chemical_prevention'):
                        pdf.set_font("Helvetica", 'B', 10)
                        pdf.cell(0, 8, "Chemical Prevention:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                        pdf.set_font("Helvetica", size=10)
                        for prevention in prevention_data['chemical_prevention']:
                            # Replace Unicode bullet points with ASCII asterisks to avoid font issues
                            prevention_text = f"  * {prevention}"
                            prevention_text = prevention_text.replace("•", "*").replace("·", "*")
                            pdf.multi_cell(content_width, 5, prevention_text)
                        pdf.ln(1)
                    
                    elif prevention_data.get('preventive_sprays'):
                        pdf.set_font("Helvetica", 'B', 12)
                        pdf.cell(0, 8, "Preventive Sprays:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                        pdf.set_font("Helvetica", size=12)
                        for spray in prevention_data['preventive_sprays']:
                            # Replace Unicode bullet points with ASCII asterisks to avoid font issues
                            spray_text = f"  * {spray}"
                            spray_text = spray_text.replace("•", "*").replace("·", "*")
                            pdf.multi_cell(content_width, 7, spray_text)
                        pdf.ln(1)
                    
                    # Biological control
                    if prevention_data.get('biological_control'):
                        pdf.set_font("Helvetica", 'B', 12)
                        pdf.cell(0, 8, "Biological Control:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                        pdf.set_font("Helvetica", size=12)
                        for control in prevention_data['biological_control']:
                            # Replace Unicode bullet points with ASCII asterisks to avoid font issues
                            control_text = f"  * {control}"
                            control_text = control_text.replace("•", "*").replace("·", "*")
                            pdf.multi_cell(content_width, 7, control_text)
                        pdf.ln(1)
                    
                    # Resistant varieties
                    if prevention_data.get('resistant_varieties'):
                        pdf.set_font("Helvetica", 'B', 12)
                        pdf.cell(0, 8, "Resistant Varieties:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                        pdf.set_font("Helvetica", size=12)
                        for variety in prevention_data['resistant_varieties']:
                            # Replace Unicode bullet points with ASCII asterisks to avoid font issues
                            variety_text = f"  * {variety}"
                            variety_text = variety_text.replace("•", "*").replace("·", "*")
                            pdf.multi_cell(content_width, 7, variety_text)
                        pdf.ln(1)
                    
                    # Field management
                    if prevention_data.get('field_management'):
                        pdf.set_font("Helvetica", 'B', 12)
                        pdf.cell(0, 8, "Field Management:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                        pdf.set_font("Helvetica", size=12)
                        for management in prevention_data['field_management']:
                            # Replace Unicode bullet points with ASCII asterisks to avoid font issues
                            management_text = f"  * {management}"
                            management_text = management_text.replace("•", "*").replace("·", "*")
                            pdf.multi_cell(content_width, 7, management_text)
                        pdf.ln(3)
            
            # Add fertilizer recommendations
            if result_data.get('fertilizer_recommendations'):
                # Section header
                pdf.set_fill_color(248, 249, 250)
                pdf.set_font("Helvetica", 'B', 14)
                pdf.set_text_color(0, 0, 0)
                pdf.cell(content_width, 10, "Fertilizer Recommendations", new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
                pdf.ln(2)
                
                fert_rec = result_data['fertilizer_recommendations']
                if fert_rec.get('immediate_treatment'):
                    treatment = fert_rec['immediate_treatment']
                    
                    # Primary fertilizer
                    if treatment.get('primary_fertilizer'):
                        pdf.set_font("Helvetica", 'B', 12)
                        pdf.cell(50, 8, "Primary Fertilizer:", new_x=XPos.RIGHT, new_y=YPos.TOP)
                        pdf.set_font("Helvetica", size=12)
                        primary_fert = treatment['primary_fertilizer']
                        # Replace Unicode bullet points with ASCII asterisks
                        primary_fert = primary_fert.replace("•", "*").replace("·", "*")
                        pdf.cell(content_width - 50, 8, f"{primary_fert}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                    
                    # Application rate
                    if treatment.get('application_rate'):
                        pdf.set_font("Helvetica", 'B', 12)
                        pdf.cell(50, 8, "Application Rate:", new_x=XPos.RIGHT, new_y=YPos.TOP)
                        pdf.set_font("Helvetica", size=12)
                        app_rate = treatment['application_rate']
                        # Replace Unicode bullet points with ASCII asterisks
                        app_rate = app_rate.replace("•", "*").replace("·", "*")
                        pdf.cell(content_width - 50, 8, f"{app_rate}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                    
                    # Application method
                    if treatment.get('application_method'):
                        pdf.set_font("Helvetica", 'B', 12)
                        pdf.cell(50, 8, "Application Method:", new_x=XPos.RIGHT, new_y=YPos.TOP)
                        pdf.set_font("Helvetica", size=12)
                        app_method = treatment['application_method']
                        # Replace Unicode bullet points with ASCII asterisks
                        app_method = app_method.replace("•", "*").replace("·", "*")
                        pdf.cell(content_width - 50, 8, f"{app_method}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                    
                    pdf.ln(3)
                
                # Nutritional correction
                if fert_rec.get('nutritional_correction') and fert_rec['nutritional_correction'].get('macro_nutrients'):
                    pdf.set_font("Helvetica", 'B', 12)
                    pdf.cell(0, 8, "Nutritional Correction - Macro Nutrients:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                    pdf.ln(2)
                    
                    nutrients = fert_rec['nutritional_correction']['macro_nutrients']
                    for nutrient, details in nutrients.items():
                        pdf.set_font("Helvetica", 'B', 11)
                        pdf.cell(0, 7, f"{nutrient.title()}:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                        pdf.set_font("Helvetica", size=11)
                        if isinstance(details, dict):
                            if details.get('form'):
                                pdf.cell(20, 6, "  Form:", new_x=XPos.RIGHT, new_y=YPos.TOP)
                                pdf.cell(content_width - 20, 6, f"{details['form']}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                            if details.get('application_rate'):
                                pdf.cell(20, 6, "  Rate:", new_x=XPos.RIGHT, new_y=YPos.TOP)
                                pdf.cell(content_width - 20, 6, f"{details['application_rate']}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                            if details.get('timing'):
                                pdf.cell(20, 6, "  Timing:", new_x=XPos.RIGHT, new_y=YPos.TOP)
                                pdf.cell(content_width - 20, 6, f"{details['timing']}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                        pdf.ln(1)
                    pdf.ln(2)
            
            # Add action plan
            if result_data.get('action_plan'):
                # Section header
                pdf.set_fill_color(248, 249, 250)
                pdf.set_font("Helvetica", 'B', 14)
                pdf.set_text_color(0, 0, 0)
                pdf.cell(content_width, 10, "Action Plan", new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
                pdf.ln(2)
                
                action_plan = result_data['action_plan']
                if action_plan.get('immediate_actions_24h'):
                    pdf.set_font("Helvetica", 'B', 12)
                    pdf.cell(0, 8, "Immediate Actions (24 Hours):", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
                    pdf.set_font("Helvetica", size=12)
                    for key, action in action_plan['immediate_actions_24h'].items():
                        if key not in ['equipment_needed', 'supplies_needed', 'estimated_cost']:
                            # Replace Unicode bullet points with ASCII asterisks to avoid font issues
                            action_text = f"  * {key.replace('_', ' ').title()}: {action}"
                            action_text = action_text.replace("•", "*").replace("·", "*")
                            pdf.multi_cell(content_width, 7, action_text)
                    pdf.ln(3)
        
        # Add footer
        pdf.set_y(-25)
        pdf.set_font("Helvetica", 'I', 8)
        pdf.set_text_color(128, 128, 128)
        pdf.cell(0, 8, "Generated by Cotton Leaf Disease Analyzer - AI-Powered Analysis", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
        pdf.cell(0, 8, f"Report generated on: {pdf.get_string_width('Report generated on: ')}", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
        
        # Save PDF to BytesIO object
        pdf_output = BytesIO()
        pdf.output(pdf_output)
        pdf_output.seek(0)
        
        # Return PDF as response
        import uuid
        filename = f"cotton_disease_analysis_{uuid.uuid4().hex[:8]}.pdf"
        return Response(
            pdf_output.getvalue(),
            mimetype='application/pdf',
            headers={'Content-Disposition': f'attachment; filename={filename}'}
        )
        
    except Exception as e:
        import traceback
        error_msg = f'Failed to generate PDF: {str(e)}'
        print(f"PDF Generation Error: {error_msg}")
        traceback.print_exc()
        return jsonify({'error': error_msg}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

# Trigger reload for env update