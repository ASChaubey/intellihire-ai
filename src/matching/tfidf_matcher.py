"""
TF-IDF and Cosine Similarity Matcher using Scikit-Learn.
Provides explainable text vector overlap between resumes and job descriptions.
Calibrated for realistic resume-to-JD document similarity.
"""
import re
from typing import Tuple
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def clean_text_for_tfidf(text: str) -> str:
    """Removes special noise characters while preserving tech terms."""
    if not text:
        return ""
    # Lowercase and clean noise
    text = text.lower()
    text = re.sub(r"[\r\n\t]+", " ", text)
    text = re.sub(r"[^\w\s\+\#\.\/\-]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def compute_tfidf_similarity(resume_text: str, jd_text: str) -> float:
    """
    Calculates normalized TF-IDF cosine similarity between resume and job description.
    Maps real-world document similarity (0.05 - 0.35 raw cosine range) to an intuitive 0.0 - 100.0 score.
    """
    clean_resume = clean_text_for_tfidf(resume_text)
    clean_jd = clean_text_for_tfidf(jd_text)

    if not clean_resume or not clean_jd:
        return 0.0

    try:
        vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            token_pattern=r"(?u)\b[a-zA-Z0-9\+\#\.\/\-]{2,}\b",
            sublinear_tf=True,
            min_df=1,
        )
        tfidf_matrix = vectorizer.fit_transform([clean_jd, clean_resume])
        raw_sim = float(cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0])

        # In resume screening, raw cosine similarity between a 1-page resume and a JD
        # naturally ranges from 0.05 (minimal overlap) to 0.35 (strong semantic alignment).
        # We use a calibrated curve so genuine alignment isn't artificially penalized.
        if raw_sim <= 0.02:
            scaled = 0.0
        elif raw_sim >= 0.35:
            scaled = 100.0
        else:
            # Calibrated curve mapping 0.02 - 0.35 to 0.0 - 100.0
            norm = (raw_sim - 0.02) / 0.33
            scaled = (norm ** 0.78) * 100.0

        return float(round(np.clip(scaled, 0.0, 100.0), 1))
    except Exception:
        return 0.0
