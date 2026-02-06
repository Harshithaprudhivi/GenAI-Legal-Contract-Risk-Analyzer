from extractor import extract_text
from clause_splitter import split_into_clauses

text = extract_text("sample_contract.pdf")
clauses = split_into_clauses(text)

for c in clauses[:5]:
    print(c["clause_id"])
    print(c["text"])
    print("------")
