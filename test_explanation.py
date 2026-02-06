from extractor import extract_text
from clause_splitter import split_into_clauses
from ner_engine import extract_legal_entities
from risk_engine import calculate_risk
from explanation_engine import generate_explanation

text = extract_text("sample_contract.pdf")
clauses = split_into_clauses(text)

sample = clauses[3]

entities = extract_legal_entities(sample["text"])
risk = calculate_risk(sample["text"], entities)
explain = generate_explanation(sample["text"], risk["risk_flags"])

print(sample["text"])
print("\nExplanation:\n")
for e in explain:
    print("-", e)
