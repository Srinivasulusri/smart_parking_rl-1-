# utils/pdf_generator.py
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import io

def make_pdf_receipt(booking: dict):
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    text = c.beginText(40, 800)
    text.setFont("Helvetica-Bold", 14)
    text.textLine("Smart Parking - Receipt")
    text.setFont("Helvetica", 11)
    text.textLine("")
    for k,v in booking.items():
        text.textLine(f"{k}: {v}")
    c.drawText(text)
    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer.getvalue()
