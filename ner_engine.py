import spacy

nlp = spacy.load("en_core_web_sm")


def extract_legal_entities(clause_text: str):
    doc = nlp(clause_text)

    entities = {
        "parties": [],
        "dates": [],
        "money": [],
        "obligations": [],
        "rights": [],
        "prohibitions": [],
        "keywords": []
    }

    # Named Entity Recognition
    for ent in doc.ents:
        if ent.label_ in ["ORG", "PERSON"]:
            entities["parties"].append(ent.text)
        elif ent.label_ == "DATE":
            entities["dates"].append(ent.text)
        elif ent.label_ == "MONEY":
            entities["money"].append(ent.text)

    # Rule-based legal signals
    text_lower = clause_text.lower()

    obligation_words = ["shall", "must", "liable", "responsible"]
    rights_words = ["may", "entitled", "allowed"]
    prohibition_words = ["shall not", "prohibited", "restricted"]

    for word in obligation_words:
        if word in text_lower:
            entities["obligations"].append(word)

    for word in rights_words:
        if word in text_lower:
            entities["rights"].append(word)

    for word in prohibition_words:
        if word in text_lower:
            entities["prohibitions"].append(word)

    # Important legal keywords
    legal_keywords = [
        "indemnity", "termination", "jurisdiction",
        "confidential", "intellectual property",
        "penalty", "arbitration", "renewal",
        "non-compete", "liability"
    ]

    for key in legal_keywords:
        if key in text_lower:
            entities["keywords"].append(key)

    return entities
