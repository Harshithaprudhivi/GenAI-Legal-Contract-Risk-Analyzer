import pdfplumber
from docx import Document
import os
import re


def clean_text(text: str) -> str:
    """Normalize spaces, line breaks, and remove junk."""
    text = re.sub(r'\s+', ' ', text)          # multiple spaces → single
    text = re.sub(r'\n+', '\n', text)        # multiple newlines → one
    return text.strip()


def extract_from_pdf(file_path: str) -> str:
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return clean_text(text)


def extract_from_docx(file_path: str) -> str:
    doc = Document(file_path)
    text = "\n".join([para.text for para in doc.paragraphs])
    return clean_text(text)


def extract_from_txt(file_path: str) -> str:
    with open(file_path, 'r', encoding='utf-8') as file:
        text = file.read()
    return clean_text(text)


def extract_text(file_path: str, original_name: str) -> str:
    ext = os.path.splitext(original_name)[1].lower()

    if ext == ".pdf":
        return extract_from_pdf(file_path)
    elif ext == ".docx":
        return extract_from_docx(file_path)
    elif ext == ".txt":
        return extract_from_txt(file_path)
    else:
        raise ValueError("Unsupported file format. Use PDF, DOCX, or TXT.")
