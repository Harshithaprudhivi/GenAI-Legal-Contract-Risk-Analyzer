import re


def split_into_clauses(text: str):
    """
    Splits contract text into numbered clauses and sub-clauses.
    Returns list of dicts with clause_id and text.
    """

    pattern = r'(\n?\s*\d+(\.\d+)*\s*[.)])'
    parts = re.split(pattern, text)

    clauses = []
    clause_id = None
    clause_text = ""

    for part in parts:
        if not part:
            continue  # skip None or empty parts

        part = part.strip()

        # Check if this part is a clause number
        if re.match(r'^\d+(\.\d+)*\s*[.)]$', part):
            # Save previous clause
            if clause_id and clause_text:
                clauses.append({
                    "clause_id": clause_id,
                    "text": clause_text.strip()
                })

            clause_id = part.replace(")", "").replace(".", "").strip()
            clause_text = ""

        else:
            clause_text += " " + part

    # Add last clause
    if clause_id and clause_text:
        clauses.append({
            "clause_id": clause_id,
            "text": clause_text.strip()
        })

    return clauses
