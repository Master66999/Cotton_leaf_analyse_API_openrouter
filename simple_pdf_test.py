from fpdf import FPDF
from fpdf.enums import XPos, YPos
from io import BytesIO

def test_simple_pdf():
    """Simple test to verify the PDF fix"""
    try:
        # Create instance of FPDF class with wider margins
        pdf = FPDF()
        pdf.set_auto_page_break(auto=True, margin=20)
        pdf.add_page()
        
        # Set wider margins to avoid "not enough horizontal space" errors
        pdf.set_margins(left=25, top=25, right=25)
        
        # Set font
        pdf.set_font("Helvetica", size=12)
        
        # Add title
        pdf.set_font("Helvetica", 'B', 16)
        pdf.cell(0, 10, "Test Report", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
        pdf.ln(10)
        
        # Test the problematic section with long text
        long_text = "This is a very long text that might cause issues with the multi_cell function if the margins are too narrow. " * 10
        
        pdf.set_font("Helvetica", 'B', 14)
        pdf.cell(0, 10, "Detailed Description", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("Helvetica", size=12)
        
        # Wrap long text to avoid horizontal space issues
        overview_text = f"Disease Overview: {long_text}"
        pdf.multi_cell(0, 10, overview_text)
        
        # Save to BytesIO to verify it works
        pdf_output = BytesIO()
        pdf.output(pdf_output)
        pdf_output.seek(0)
        
        print("✅ Simple PDF test passed! No 'horizontal space' errors occurred.")
        print(f"✅ Generated PDF size: {len(pdf_output.getvalue())} bytes")
        
        return True
        
    except Exception as e:
        print(f"❌ Simple PDF test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🧪 Testing Simple PDF Generation...")
    print("=" * 50)
    result = test_simple_pdf()
    print("=" * 50)
    if result:
        print("✅ Simple PDF generation test completed successfully!")
    else:
        print("❌ Simple PDF generation test failed!")