import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import textwrap
from models import Complaint

class PDFGenerator:
    def __init__(self):
        self.output_dir = "./backend/data/pdfs"
        
        # Ensure path exists
        os.makedirs(os.path.abspath(self.output_dir), exist_ok=True)
        
    def generate_fir_pdf(self, complaint: Complaint) -> str:
        pdf_path = os.path.join(self.output_dir, f"{complaint.fir_token}.pdf")
        
        c = canvas.Canvas(os.path.abspath(pdf_path), pagesize=letter)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(200, 750, "FIRST INFORMATION REPORT (FIR)")
        
        c.setFont("Helvetica", 12)
        c.drawString(50, 700, f"FIR Token: {complaint.fir_token}")
        c.drawString(50, 680, f"Date: {complaint.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
        c.drawString(50, 660, f"Status: {complaint.status}")
        c.drawString(50, 640, f"Category: {complaint.category or 'N/A'}")
        
        y_pos = 600
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, y_pos, "Extracted Information:")
        y_pos -= 20
        
        c.setFont("Helvetica", 12)
        for key, value in complaint.extracted_data.items():
            if value:
                c.drawString(70, y_pos, f"{key.replace('_', ' ').title()}: {value}")
                y_pos -= 20
                if y_pos < 50:
                    c.showPage()
                    y_pos = 750
                    
        y_pos -= 20
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, y_pos, "Summary:")
        y_pos -= 20
        c.setFont("Helvetica", 12)
        
        summary_text = complaint.summary or "N/A"
        lines = textwrap.wrap(summary_text, width=80)
        for line in lines:
            c.drawString(70, y_pos, line)
            y_pos -= 20
            if y_pos < 50:
                c.showPage()
                y_pos = 750
                
        c.save()
        return pdf_path

pdf_generator = PDFGenerator()
