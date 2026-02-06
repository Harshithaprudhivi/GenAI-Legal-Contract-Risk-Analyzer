from extractor import extract_text
from clause_splitter import split_into_clauses
from ner_engine import extract_legal_entities

text = extract_text("sample_contract.pdf")
clauses = split_into_clauses(text)

sample_clause = clauses[2]["text"]

entities = extract_legal_entities(sample_clause)

print(sample_clause)
print("\nExtracted Entities:\n", entities)
