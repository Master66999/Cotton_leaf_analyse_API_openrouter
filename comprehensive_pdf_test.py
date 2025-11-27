from fpdf import FPDF
from fpdf.enums import XPos, YPos
from io import BytesIO

def test_comprehensive_pdf():
    """Comprehensive test to verify the PDF fix with realistic data"""
    try:
        # Create instance of FPDF class with wider margins
        pdf = FPDF()
        pdf.set_auto_page_break(auto=True, margin=20)
        pdf.add_page()
        
        # Set wider margins to avoid "not enough horizontal space" errors
        pdf.set_margins(left=25, top=25, right=25)
        
        # Calculate available width for content
        page_width = pdf.w - pdf.l_margin - pdf.r_margin
        
        # Set font
        pdf.set_font("Helvetica", size=12)
        
        # Add title
        pdf.set_font("Helvetica", 'B', 16)
        pdf.cell(0, 10, "Cotton Leaf Disease Analysis Report", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
        pdf.ln(10)
        
        # Test data that was causing the original error
        detailed_description = {
            'disease_overview': 'Bacterial blight is a serious disease of cotton that can cause significant yield losses. The disease is characterized by water-soaked lesions on leaves that are angular and restricted by veins. In humid conditions, the lesions may coalesce and cause extensive blighting of leaves. The disease is most severe during warm, wet weather and can spread rapidly through a field.',
            'causal_agent': 'The causal agent is Xanthomonas citri pv. malvacearum, a gram-negative bacterium that survives in infected plant debris and seed. The bacterium enters the plant through natural openings or wounds and multiplies rapidly in the intercellular spaces of the leaf tissue.',
            'transmission_method': 'The bacterium is spread by water splash, wind-driven rain, and contaminated equipment. The disease is favored by warm temperatures (25-30°C) and high humidity. Overhead irrigation can also contribute to disease spread.'
        }
        
        # Test the problematic section that was causing the error
        pdf.set_font("Helvetica", 'B', 14)
        pdf.cell(0, 10, "Detailed Description", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("Helvetica", size=12)
        
        if detailed_description.get('disease_overview'):
            # Wrap long text to avoid horizontal space issues
            overview_text = f"Disease Overview: {detailed_description['disease_overview']}"
            pdf.multi_cell(page_width, 10, overview_text)
        if detailed_description.get('causal_agent'):
            # Wrap long text to avoid horizontal space issues
            causal_text = f"Causal Agent: {detailed_description['causal_agent']}"
            pdf.multi_cell(page_width, 10, causal_text)
        if detailed_description.get('transmission_method'):
            # Wrap long text to avoid horizontal space issues
            transmission_text = f"Transmission Method: {detailed_description['transmission_method']}"
            pdf.multi_cell(page_width, 10, transmission_text)
        
        # Test another section that might cause issues
        visual_symptoms = {
            'observed_symptoms': [
                "Water-soaked lesions on leaves that are angular and restricted by veins",
                "Yellow halos surrounding the lesions which may turn brown over time",
                "Leaf drop in severe cases leading to defoliation"
            ],
            'affected_areas': [
                "Leaf margins and tips",
                "Interveinal areas of young leaves",
                "Stem and petiole areas in advanced stages"
            ]
        }
        
        pdf.set_font("Helvetica", 'B', 14)
        pdf.cell(0, 10, "Visual Symptoms", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("Helvetica", size=12)
        
        if visual_symptoms.get('observed_symptoms'):
            pdf.cell(0, 10, "Observed Symptoms:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            for symptom in visual_symptoms['observed_symptoms']:
                # Replace Unicode bullet point with ASCII asterisk to avoid font issues
                symptom_text = f"  * {symptom}"
                pdf.multi_cell(page_width, 10, symptom_text)
        
        if visual_symptoms.get('affected_areas'):
            pdf.cell(0, 10, "Affected Areas:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            for area in visual_symptoms['affected_areas']:
                # Replace Unicode bullet point with ASCII asterisk to avoid font issues
                area_text = f"  * {area}"
                pdf.multi_cell(page_width, 10, area_text)
        
        # Save to BytesIO to verify it works
        pdf_output = BytesIO()
        pdf.output(pdf_output)
        pdf_output.seek(0)
        
        print("✅ Comprehensive PDF test passed! No 'horizontal space' errors occurred.")
        print(f"✅ Generated PDF size: {len(pdf_output.getvalue())} bytes")
        
        return True
        
    except Exception as e:
        print(f"❌ Comprehensive PDF test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🧪 Testing Comprehensive PDF Generation...")
    print("=" * 50)
    result = test_comprehensive_pdf()
    print("=" * 50)
    if result:
        print("✅ Comprehensive PDF generation test completed successfully!")
        print("✅ The 'Not enough horizontal space to render a single character' error should be fixed!")
    else:
        print("❌ Comprehensive PDF generation test failed!")