import os
import json
from sentence_transformers import SentenceTransformer, util

# Load model once
model = SentenceTransformer('all-MiniLM-L6-v2')

# Correct path to templates
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
template_path = os.path.join(BASE_DIR, "knowledge_base", "clause_templates.json")

with open(template_path, "r") as f:
    templates = json.load(f)

template_texts = [t["text"] for t in templates]
template_embeddings = model.encode(template_texts, convert_to_tensor=True)


def find_similar_template(clause_text: str):
    clause_embedding = model.encode(clause_text, convert_to_tensor=True)

    similarities = util.cos_sim(clause_embedding, template_embeddings)
    best_match_idx = similarities.argmax()

    best_template = templates[int(best_match_idx)]

    return {
        "suggested_title": best_template["title"],
        "suggested_clause": best_template["text"],
        "similarity_score": float(similarities[0][best_match_idx])
    }
