from extractor import extract_text
from clause_splitter import split_into_clauses
from ner_engine import extract_legal_entities
from risk_engine import calculate_risk
from explanation_engine import generate_explanation
from similarity_engine import find_similar_template
from report_generator import generate_pdf_report

text = extract_text("sample_contract.pdf")
clauses = split_into_clauses(text)

analysis_results = []

for clause in clauses[:10]:  # test first 10 clauses
    entities = extract_legal_entities(clause["text"])
    risk = calculate_risk(clause["text"], entities)
    explanation = generate_explanation(clause["text"], risk["risk_flags"])
    suggestion = find_similar_template(clause["text"])

    analysis_results.append({
        "clause_id": clause["clause_id"],
        "clause_text": clause["text"],
        "risk": risk,
        "explanation": explanation,
        "suggestion": suggestion
    })

generate_pdf_report(analysis_results)

print("PDF report generated!")
