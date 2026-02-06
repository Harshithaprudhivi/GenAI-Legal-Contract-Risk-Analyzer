from extractor import extract_text

text = extract_text("sample_contract.pdf")
print(text[:1000])  # print first 1000 chars
