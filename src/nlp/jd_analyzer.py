"""
Job Description Analyzer.
Extracts required skills, title, and key competencies from any job description.
"""
from typing import Dict, List
from .extractor import extract_skills


def analyze_job_description(jd_text: str) -> Dict[str, List[str]]:
    """
    Extracts all required technical skills from the provided Job Description.
    """
    if not jd_text or not jd_text.strip():
        return {"required_skills": []}

    skills = extract_skills(jd_text)
    return {
        "required_skills": skills,
    }
