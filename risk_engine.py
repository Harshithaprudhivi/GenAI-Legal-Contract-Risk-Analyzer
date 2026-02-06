def calculate_risk(clause_text: str, entities: dict):
    text = clause_text.lower()

    risk_score = 0
    risk_flags = []

    risk_rules = [
        ("indemnify", 4, "Indemnity clause (high liability)"),
        ("indemnity", 4, "Indemnity clause (high liability)"),
        ("sole discretion", 3, "One-sided decision power"),
        ("terminate at any time", 3, "Unilateral termination"),
        ("penalty", 3, "Penalty or damages involved"),
        ("liquidated damages", 3, "Pre-defined damages"),
        ("auto renew", 2, "Auto renewal risk"),
        ("lock-in", 2, "Lock-in period"),
        ("non-compete", 3, "Business restriction"),
        ("unlimited liability", 4, "Unlimited liability risk"),
        ("arbitration", 2, "Arbitration clause"),
        ("jurisdiction", 2, "Jurisdiction constraint"),
    ]

    for phrase, weight, flag in risk_rules:
        if phrase in text:
            risk_score += weight
            risk_flags.append(flag)

    # Extra signals from NER
    if entities["prohibitions"]:
        risk_score += 1

    if entities["obligations"] and not entities["rights"]:
        risk_score += 1
        risk_flags.append("Obligations without rights")

    # Risk level classification
    if risk_score >= 7:
        level = "High"
    elif risk_score >= 4:
        level = "Medium"
    else:
        level = "Low"

    return {
        "risk_score": risk_score,
        "risk_level": level,
        "risk_flags": risk_flags
    }
