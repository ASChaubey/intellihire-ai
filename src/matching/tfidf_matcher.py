"""
TF-IDF and Cosine Similarity Matcher using Scikit-Learn.
Provides explainable text vector overlap between resumes and job descriptions.
"""
from typing import Tuple
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def compute_tfidf_similarity(resume_text: str, jd_text: str) -> float:
    """
    Calculates normalized TF-IDF cosine similarity between resume and job description.
    Returns float percentage between 0.0 and 100.0.
    """
    if not resume_text or not jd_text:
        return 0.0

    try:
        vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            token_pattern=r"(?u)\b[a-zA-Z0-9\+\#\.\/]{2,}\b"
        )
        tfidf_matrix = vectorizer.fit_transform([jd_text, resume_text])
        raw_sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        # In NLP document matching, cosine similarity between different documents normally spans 0.05 - 0.50.
        # Scale to an intuitive 0-100 range:
        scaled = min(100.0, raw_sim * 180.0)
        return float(round(np.clip(scaled, 0.0, 100.0), 1))
    except Exception:
        return 0.0
