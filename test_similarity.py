from extractor import extract_text
from clause_splitter import split_into_clauses
from similarity_engine import find_similar_template

text = extract_text("sample_contract.pdf")
clauses = split_into_clauses(text)

sample = clauses[5]["text"]

result = find_similar_template(sample)

print("Original Clause:\n", sample)
print("\nSuggested Safer Clause:\n", result)
