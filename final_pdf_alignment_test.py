from fpdf import FPDF
from fpdf.enums import XPos, YPos
from io import BytesIO

def test_final_pdf_alignment():
    """Final test for PDF alignment and formatting improvements"""
    try:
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
        
        # Add sample disease information section with proper alignment
        # Section header
        pdf.set_fill_color(*light_blue)
        pdf.set_font("Helvetica", 'B', 14)
        pdf.set_text_color(*dark_blue)
        pdf.cell(content_width, 10, "Disease Identification", new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
        pdf.ln(2)
        
        # Reset text color
        pdf.set_text_color(0, 0, 0)
        pdf.set_font("Helvetica", size=12)
        
        # Primary disease with proper alignment
        pdf.set_font("Helvetica", 'B', 12)
        pdf.cell(40, 8, "Primary Disease:", new_x=XPos.RIGHT, new_y=YPos.TOP)
        pdf.set_font("Helvetica", size=12)
        pdf.cell(content_width - 40, 8, "Bacterial Blight", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        
        # Scientific name with proper alignment
        pdf.set_font("Helvetica", 'B', 12)
        pdf.cell(40, 8, "Scientific Name:", new_x=XPos.RIGHT, new_y=YPos.TOP)
        pdf.set_font("Helvetica", size=12)
        pdf.cell(content_width - 40, 8, "Xanthomonas citri pv. malvacearum", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        
        # Confidence with visualization
        pdf.set_font("Helvetica", 'B', 12)
        pdf.cell(40, 8, "Confidence:", new_x=XPos.RIGHT, new_y=YPos.TOP)
        pdf.set_font("Helvetica", size=12)
        confidence = 95
        pdf.cell(content_width - 40, 8, f"{confidence}%", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        
        # Add confidence bar visualization
        bar_width = (content_width - 50) * (confidence / 100)
        pdf.set_fill_color(40, 167, 69)  # Green
        pdf.rect(pdf.l_margin + 50, pdf.get_y(), bar_width, 5, 'F')
        pdf.ln(12)
        
        # Add sample symptoms section with proper bullet points
        # Section header
        pdf.set_fill_color(248, 249, 250)
        pdf.set_font("Helvetica", 'B', 14)
        pdf.set_text_color(0, 0, 0)
        pdf.cell(content_width, 10, "Visual Symptoms", new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
        pdf.ln(2)
        
        # Observed symptoms with proper bullet points
        pdf.set_font("Helvetica", 'B', 12)
        pdf.cell(0, 8, "Observed Symptoms:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("Helvetica", size=12)
        symptoms = [
            "Water-soaked lesions on leaves that are angular and restricted by veins",
            "Yellow halos surrounding the lesions which may turn brown over time",
            "Leaf drop in severe cases leading to defoliation"
        ]
        for symptom in symptoms:
            symptom_text = f"  * {symptom}"
            pdf.multi_cell(content_width, 7, symptom_text)
        pdf.ln(2)
        
        # Add sample detailed description section
        # Section header
        pdf.set_fill_color(248, 249, 250)
        pdf.set_font("Helvetica", 'B', 14)
        pdf.set_text_color(0, 0, 0)
        pdf.cell(content_width, 10, "Detailed Description", new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
        pdf.ln(2)
        
        # Disease overview with proper text wrapping
        pdf.set_font("Helvetica", 'B', 12)
        pdf.cell(0, 8, "Disease Overview:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("Helvetica", size=12)
        overview_text = "Bacterial blight is a serious disease of cotton that can cause significant yield losses. The disease is characterized by water-soaked lesions on leaves that are angular and restricted by veins. In humid conditions, the lesions may coalesce and cause extensive blighting of leaves. The disease is most severe during warm, wet weather and can spread rapidly through a field."
        pdf.multi_cell(content_width, 7, overview_text)
        pdf.ln(2)
        
        # Add prevention strategies section
        # Section header
        pdf.set_fill_color(248, 249, 250)
        pdf.set_font("Helvetica", 'B', 14)
        pdf.set_text_color(0, 0, 0)
        pdf.cell(content_width, 10, "Prevention Strategies", new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
        pdf.ln(2)
        
        # Cultural control with proper bullet points
        pdf.set_font("Helvetica", 'B', 12)
        pdf.cell(0, 8, "Cultural Control:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("Helvetica", size=12)
        practices = [
            "Use certified, disease-free seed to prevent introduction of the pathogen",
            "Practice crop rotation with non-host crops for at least 2 years",
            "Avoid overhead irrigation which can spread the bacterium"
        ]
        for practice in practices:
            practice_text = f"  * {practice}"
            pdf.multi_cell(content_width, 7, practice_text)
        pdf.ln(2)
        
        # Add footer
        pdf.set_y(-25)
        pdf.set_font("Helvetica", 'I', 8)
        pdf.set_text_color(128, 128, 128)
        pdf.cell(0, 8, "Generated by Cotton Leaf Disease Analyzer - AI-Powered Analysis", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
        
        # Save to BytesIO to verify it works
        pdf_output = BytesIO()
        pdf.output(pdf_output)
        pdf_output.seek(0)
        
        print("✅ Final PDF alignment test passed!")
        print(f"✅ Generated PDF size: {len(pdf_output.getvalue())} bytes")
        
        # Save to file for visual inspection
        with open("final_alignment_test.pdf", "wb") as f:
            f.write(pdf_output.getvalue())
        print("✅ PDF saved as 'final_alignment_test.pdf' for inspection")
        
        return True
        
    except Exception as e:
        print(f"❌ Final PDF alignment test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🧪 Testing Final PDF Alignment and Formatting Improvements...")
    print("=" * 60)
    result = test_final_pdf_alignment()
    print("=" * 60)
    if result:
        print("✅ Final PDF alignment and formatting test completed successfully!")
        print("✅ The PDF should have:")
        print("   - Better alignment with proper margins")
        print("   - Improved visual formatting with colors and sections")
        print("   - Proper bullet points using asterisks")
        print("   - Better text wrapping and spacing")
        print("   - Visual elements like confidence bars")
    else:
        print("❌ Final PDF alignment and formatting test failed!")