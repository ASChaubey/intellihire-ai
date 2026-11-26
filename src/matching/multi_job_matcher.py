"""
Multi-Job Matching Module.
Compares a single candidate resume across multiple predefined job profiles
to discover the candidate's optimal career fit.
"""
from typing import Any, Dict, List
from ..config import SAMPLE_JOB_DESCRIPTIONS
from .scoring import evaluate_resume_match
from ..nlp.jd_analyzer import analyze_job_description


def match_against_multiple_jobs(resume_text: str, candidate_profile: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Evaluates candidate against all 4 standard job profiles.
    Returns sorted list from highest to lowest matching role.
    """
    results = []
    for role_name, data in SAMPLE_JOB_DESCRIPTIONS.items():
        jd_text = data["description"]
        jd_analysis = analyze_job_description(jd_text)
        eval_res = evaluate_resume_match(
            resume_text=resume_text,
            candidate_profile=candidate_profile,
            jd_text=jd_text,
            required_skills=jd_analysis["required_skills"]
        )
        results.append({
            "role": role_name,
            "title": data["title"],
            "experience": data["experience"],
            "match_score": eval_res["match_score"],
            "matched_skills": eval_res["matched_skills"],
            "missing_skills": eval_res["missing_skills"],
            "status": eval_res["status"],
        })

    results.sort(key=lambda x: x["match_score"], reverse=True)
    return results
