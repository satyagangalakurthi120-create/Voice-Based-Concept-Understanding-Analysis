from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(topic, transcript, score, feedback, filename):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(Paragraph("<b>Voice-Based Concept Understanding Analyzer</b>", styles["Title"]))
    elements.append(Paragraph(f"<b>Topic:</b> {topic}", styles["BodyText"]))
    elements.append(Paragraph(f"<b>Transcript:</b> {transcript}", styles["BodyText"]))
    elements.append(Paragraph(f"<b>Score:</b> {score}/100", styles["BodyText"]))
    elements.append(Paragraph(f"<b>AI Feedback:</b> {feedback}", styles["BodyText"]))

    doc.build(elements)