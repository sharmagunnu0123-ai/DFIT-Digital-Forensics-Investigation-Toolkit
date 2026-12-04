from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from pathlib import Path

output = Path(__file__).resolve().parent / "sample_report.pdf"

pdf = canvas.Canvas(str(output), pagesize=A4)

pdf.setTitle("DFIT Sample Evidence Report")
pdf.setAuthor("DFIT Academic Project")
pdf.setSubject("Simulated Digital Forensic Evidence")

pdf.setFillColorRGB(0.06, 0.16, 0.26)
pdf.rect(0, 740, 595, 102, fill=1, stroke=0)

pdf.setFillColorRGB(1, 1, 1)
pdf.setFont("Helvetica-Bold", 24)
pdf.drawString(40, 790, "DFIT")

pdf.setFont("Helvetica", 13)
pdf.drawString(40, 760, "Sample Digital Evidence Report")

pdf.setFillColorRGB(0, 0, 0)
pdf.setFont("Helvetica", 12)

lines = [
    "Evidence ID: PDF-001",
    "Case: Suspicious Login Investigation",
    "Classification: Simulated Evidence",
    "Investigation Date: 04 December 2026",
    "Purpose: Digital Forensic Testing",
    "",
    "Investigation Findings:",
    "Repeated failed login attempts were observed.",
    "Further examination is recommended.",
    "",
    "This document is fictional and intended",
    "for academic and forensic demonstration only."
]

y = 690

for line in lines:
    pdf.drawString(40, y, line)
    y -= 25

pdf.setFont("Helvetica-Oblique", 10)
pdf.drawString(40, 50, "DFIT | Academic Demonstration")

pdf.save()

print("Sample PDF created successfully!")
print(output)