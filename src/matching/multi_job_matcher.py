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
    Evaluates candidate against all standard job profiles with calibrated matching.
    Returns sorted list from highest to lowest matching role with salary and eligibility details.
    """
    results = []
    for role_name, data in SAMPLE_JOB_DESCRIPTIONS.items():
        jd_text = data["description"]
        jd_analysis = analyze_job_description(jd_text)
        eval_res = evaluate_resume_match(
            resume_text=resume_text,
            candidate_profile=candidate_profile,
            jd_text=jd_text,
            required_skills=jd_analysis["required_skills"],
            preferred_skills=jd_analysis.get("preferred_skills", []),
            threshold_shortlist=55.0,
            threshold_review=35.0,
        )
        score = eval_res["match_score"]
        if score >= 55.0:
            eligibility_verdict = "🎉 Strongly Eligible (High Match)"
            is_eligible = True
        elif score >= 35.0:
            eligibility_verdict = "✅ Eligible (Good Foundation with minor skill gaps)"
            is_eligible = True
        else:
            eligibility_verdict = "⚠️ Potential Match (Requires Upskilling)"
            is_eligible = False

        results.append({
            "role": role_name,
            "title": data.get("title", role_name),
            "experience": data.get("experience", "0 - 2 Years"),
            "salary_fresher": data.get("salary_fresher", "₹3.5 LPA - ₹6.0 LPA"),
            "salary_experienced": data.get("salary_experienced", "₹8.0 LPA - ₹15.0 LPA"),
            "target_companies": data.get("target_companies", "IT Services & Tech Startups"),
            "match_score": score,
            "matched_skills": eval_res["matched_skills"],
            "missing_skills": eval_res["missing_skills"],
            "status": eval_res["status"],
            "eligibility_verdict": eligibility_verdict,
            "is_eligible": is_eligible,
        })

    results.sort(key=lambda x: x["match_score"], reverse=True)
    return results
