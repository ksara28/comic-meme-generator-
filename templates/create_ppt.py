from pptx import Presentation
from pptx.util import Inches, Pt
from reportlab.pdfgen import canvas

# Create presentation
prs = Presentation()

# Title slide
slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
subtitle = slide.placeholders[1]
title.text = "Cosmic Meme Oracle 🔮🥔"
subtitle.text = "A Fun Fortune Teller Web App"

# About slide
layout = prs.slide_layouts[1]
slide = prs.slides.add_slide(layout)
slide.shapes.title.text = "About the Project"
slide.placeholders[1].text = (
    "Cosmic Meme Oracle is a web app built with Flask.\n"
    "It generates funny fortunes, lucky numbers, memes,\n"
    "and speaks in different languages (English, Hindi, Tamil,\n"
    "Malayalam, Kannada, Telugu)."
)

# Features slide
slide = prs.slides.add_slide(layout)
slide.shapes.title.text = "Key Features"
slide.placeholders[1].text = (
    "✔ Random Fortune Messages\n"
    "✔ Multi-Language Support\n"
    "✔ Meme Integration\n"
    "✔ Lucky Number Generator\n"
    "✔ Text-to-Speech Support"
)

# Save PPT
pptx_file = "Meme_Fortune_Teller_Presentation.pptx"
prs.save(pptx_file)

# Save PDF
pdf_file = "Meme_Fortune_Teller_Presentation.pdf"
c = canvas.Canvas(pdf_file)
c.setFont("Helvetica-Bold", 20)
c.drawString(100, 800, "Cosmic Meme Oracle 🔮🥔")
c.setFont("Helvetica", 14)
c.drawString(100, 760, "A Fun Fortune Teller Web App")
c.drawString(100, 700, "About the Project:")
c.setFont("Helvetica", 12)
c.drawString(120, 680, "Built with Flask, generates fortunes, memes, lucky numbers,")
c.drawString(120, 660, "and speaks in 6 languages.")
c.drawString(100, 620, "Key Features:")
c.drawString(120, 600, "✔ Random Fortune Messages")
c.drawString(120, 580, "✔ Multi-Language Support")
c.drawString(120, 560, "✔ Meme Integration")
c.drawString(120, 540, "✔ Lucky Number Generator")
c.drawString(120, 520, "✔ Text-to-Speech Support")
c.save()

print(f"PPT saved as {pptx_file}")
print(f"PDF saved as {pdf_file}")
