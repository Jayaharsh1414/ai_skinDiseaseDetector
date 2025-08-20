from reportlab.pdfgen import canvas

def generate_report(disease, confidence, output_pdf="static/report.pdf"):
    c = canvas.Canvas(output_pdf)
    c.drawString(100, 800, "Skin Disease Detection Report")
    c.drawString(100, 780, f"Diagnosis: {disease}")
    c.drawString(100, 760, f"Confidence: {confidence:.2f}")
    c.drawString(100, 740, "Remedy: Consult a dermatologist for definitive diagnosis and treatment.")
    c.save()
