def generate_explanation(clause_text: str, risk_flags: list):
    text = clause_text.lower()

    explanations = []

    explanation_map = {

    # Liability / Risk
    "indemnity": "You may be legally responsible for losses, damages, or legal claims arising from this agreement.",
    "indemnify": "You agree to compensate the other party for certain losses or damages.",
    "liability": "This defines who is responsible if something goes wrong.",
    "unlimited liability": "Your financial responsibility is not capped — this is very risky.",
    "damages": "This refers to money you may have to pay if terms are violated.",
    "penalty": "You may have to pay a fine if you do not follow this clause.",
    "liquidated damages": "Pre-decided compensation you must pay for specific failures.",

    # Termination
    "terminate": "This explains how and when the agreement can be ended.",
    "termination": "Conditions under which the contract can be cancelled.",
    "breach": "Failure to follow terms can lead to contract termination.",
    "notice period": "You must inform the other party before ending the contract.",

    # Renewal / Lock-in
    "renewal": "The contract may automatically continue unless stopped.",
    "auto renew": "The agreement renews automatically without notice.",
    "lock-in": "You cannot exit the contract before a fixed period.",

    # Payments
    "payment": "This clause defines how and when payments must be made.",
    "fees": "You are required to pay charges for the services.",
    "invoice": "Payments will be made based on invoices raised.",
    "late payment": "Delay in payment may attract penalties or interest.",

    # Rights / Restrictions
    "non-compete": "You are restricted from doing similar business elsewhere.",
    "exclusive": "You cannot work with other similar service providers.",
    "restriction": "Limits your actions under this agreement.",
    "prohibited": "You are not allowed to perform certain actions.",

    # Confidentiality / IP
    "confidential": "You must keep certain information private and not disclose it.",
    "nda": "You cannot share sensitive information with outsiders.",
    "intellectual property": "This defines who owns the ideas, work, or content created.",
    "copyright": "Ownership of created material is defined here.",
    "trademark": "Use of brand names or logos is restricted.",

    # Dispute Handling
    "jurisdiction": "This decides which court or location will handle disputes.",
    "arbitration": "Disputes will be settled outside court through arbitration.",
    "governing law": "The laws of a specific place will apply to this contract.",

    # Obligations
    "shall": "This indicates a mandatory responsibility you must follow.",
    "must": "This is a compulsory requirement.",
    "responsible": "You are accountable for fulfilling this part.",
    "obligation": "A duty you are legally bound to perform.",

    # Service / Deliverables
    "services": "This defines the work or service to be provided.",
    "deliverables": "Specific outputs you must provide under the agreement.",
    "performance": "Standards you must meet while delivering services.",

}


    for key, explanation in explanation_map.items():
        if key in text and explanation not in explanations:
            explanations.append(explanation)


    # Add risk-based explanations
    for flag in risk_flags:
        explanations.append(f"⚠️ Risk Notice: {flag}")

    if not explanations:
        explanations.append("This clause defines general responsibilities between the parties.")

    return explanations
