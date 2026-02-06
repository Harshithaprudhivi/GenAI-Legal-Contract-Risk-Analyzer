import streamlit as st
import tempfile

from extractor import extract_text
from clause_splitter import split_into_clauses
from ner_engine import extract_legal_entities
from risk_engine import calculate_risk
from explanation_engine import generate_explanation
from similarity_engine import find_similar_template
from report_generator import generate_pdf_report


st.set_page_config(page_title="GenAI Legal Assistant", layout="wide")

st.title("⚖️ GenAI Legal Contract Risk Analyzer for SMEs")

uploaded_file = st.file_uploader(
    "Upload Contract (PDF/DOCX/TXT)",
    type=["pdf", "docx", "txt"]
)

if uploaded_file:

    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(uploaded_file.read())
        file_path = tmp.name

    st.success("File uploaded successfully. Processing...")

    # Run pipeline
    text = extract_text(file_path, uploaded_file.name)
    clauses = split_into_clauses(text)

    analysis_results = []

    for clause in clauses:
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

    st.success("Analysis Complete!")

    # Show results
    for item in analysis_results[:15]:
        risk_level = item["risk"]["risk_level"]

        color_icon = {
            "Low": "🟢",
            "Medium": "🟡",
            "High": "🔴"
        }[risk_level]

        with st.expander(f"{color_icon} Clause {item['clause_id']} — Risk: {risk_level}"):

            st.write("**Clause Text:**")
            st.write(item["clause_text"])

            if item["risk"]["risk_flags"]:
                st.write("**⚠️ Risk Flags:**")
                for flag in item["risk"]["risk_flags"]:
                    st.warning(flag)

            st.write("**Explanation:**")
            for exp in item["explanation"]:
                st.write(f"- {exp}")

            st.write("**Suggested Safer Clause:**")
            st.info(item["suggestion"]["suggested_clause"])

            st.caption(
                f"Similarity Score: {round(item['suggestion']['similarity_score'], 2)}"
            )

    # Generate PDF
    generate_pdf_report(analysis_results, "contract_report.pdf")

    with open("contract_report.pdf", "rb") as f:
        st.download_button(
            "📥 Download Full PDF Report",
            f,
            file_name="contract_report.pdf"
        )
