from PIL import Image, ImageDraw
from PIL.TiffImagePlugin import IFDRational
from pathlib import Path

output = Path(__file__).resolve().parent / "sample_image.jpg"

img = Image.new("RGB", (1000, 600), "#102A43")
draw = ImageDraw.Draw(img)

draw.rectangle((40, 40, 960, 560), outline="#00D4FF", width=4)

draw.text((100, 180), "DFIT - SAMPLE DIGITAL EVIDENCE", fill="white")
draw.text((100, 240), "Evidence ID: IMG-001", fill="white")
draw.text((100, 290), "Purpose: Forensic Metadata Analysis", fill="white")
draw.text((100, 340), "SIMULATED EVIDENCE", fill="#00D4FF")

exif = Image.Exif()
exif[271] = "DFIT Simulation"
exif[272] = "Sample Camera"
exif[306] = "2026:12:04 10:30:00"
exif[315] = "DFIT Academic Project"

exif[34853] = {
    1: "N",
    2: (IFDRational(23), IFDRational(15), IFDRational(0)),
    3: "E",
    4: (IFDRational(77), IFDRational(25), IFDRational(0))
}

img.save(output, exif=exif)

print("Sample image created successfully!")
print(output)