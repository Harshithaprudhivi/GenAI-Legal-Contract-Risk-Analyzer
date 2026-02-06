from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf_report(analysis_results, output_path="contract_report.pdf"):
    doc = SimpleDocTemplate(output_path)
    styles = getSampleStyleSheet()
    elements = []

    title = "Contract Risk Analysis Report"
    elements.append(Paragraph(title, styles['Title']))
    elements.append(Spacer(1, 12))

    for item in analysis_results:
        clause_header = f"Clause {item['clause_id']} — Risk: {item['risk']['risk_level']}"
        elements.append(Paragraph(clause_header, styles['Heading2']))
        elements.append(Spacer(1, 6))

        elements.append(Paragraph("<b>Clause Text:</b>", styles['Normal']))
        elements.append(Paragraph(item['clause_text'], styles['Normal']))
        elements.append(Spacer(1, 6))

        elements.append(Paragraph("<b>Explanation:</b>", styles['Normal']))
        for exp in item['explanation']:
            elements.append(Paragraph(f"- {exp}", styles['Normal']))
        elements.append(Spacer(1, 6))

        elements.append(Paragraph("<b>Suggested Safer Clause:</b>", styles['Normal']))
        elements.append(Paragraph(item['suggestion']['suggested_clause'], styles['Normal']))
        elements.append(Spacer(1, 12))

    doc.build(elements)
