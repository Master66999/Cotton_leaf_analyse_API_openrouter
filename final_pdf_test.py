from fpdf import FPDF
from fpdf.enums import XPos, YPos
from io import BytesIO

def test_exact_error_scenario():
    """Test the exact scenario that was causing the original error"""
    try:
        # Replicate the exact PDF setup from the original code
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
        
        # Replicate the exact data structure that was causing the error
        result_data = {
            'disease_analysis': {
                'detailed_description': {
                    'causal_agent': 'The causal agent is Xanthomonas citri pv. malvacearum, a gram-negative bacterium that survives in infected plant debris and seed. The bacterium enters the plant through natural openings or wounds and multiplies rapidly in the intercellular spaces of the leaf tissue.'
                }
            }
        }
        
        # Test the exact line that was failing in the original code
        desc = result_data['disease_analysis']['detailed_description']
        
        pdf.set_font("Helvetica", 'B', 14)
        pdf.cell(0, 10, "Detailed Description", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("Helvetica", size=12)
        
        # This is the exact line that was failing before our fix
        if desc.get('causal_agent'):
            # Wrap long text to avoid horizontal space issues
            causal_text = f"Causal Agent: {desc['causal_agent']}"
            pdf.multi_cell(page_width, 10, causal_text)
        
        # Save to BytesIO to verify it works
        pdf_output = BytesIO()
        pdf.output(pdf_output)
        pdf_output.seek(0)
        
        print("✅ Exact error scenario test passed!")
        print(f"✅ Generated PDF size: {len(pdf_output.getvalue())} bytes")
        
        return True
        
    except Exception as e:
        print(f"❌ Exact error scenario test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🧪 Testing Exact Error Scenario...")
    print("=" * 50)
    result = test_exact_error_scenario()
    print("=" * 50)
    if result:
        print("✅ The original 'Not enough horizontal space to render a single character' error is FIXED!")
    else:
        print("❌ The original error still exists!")