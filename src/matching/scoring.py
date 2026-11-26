"""
Composite Candidate Match Scoring and Transparent Explainability Engine.
Blends Direct Skill Coverage (60%) and TF-IDF Semantic Relevance (40%).
"""
from typing import Any, Dict, List
from .tfidf_matcher import compute_tfidf_similarity


def evaluate_resume_match(
    resume_text: str,
    candidate_profile: Dict[str, Any],
    jd_text: str,
    required_skills: List[str]
) -> Dict[str, Any]:
    """
    Evaluates a candidate resume against a job description.

    Returns:
        Dict containing match_score, matched_skills, missing_skills,
        and human-friendly explanation.
    """
    candidate_skills = set(candidate_profile.get("skills", []))
    req_skills_set = set(required_skills)

    matched = sorted(list(candidate_skills.intersection(req_skills_set)))
    missing = sorted(list(req_skills_set - candidate_skills))

    # 1. Skill Match Percentage (0 - 100)
    if req_skills_set:
        skill_score = (len(matched) / len(req_skills_set)) * 100.0
    else:
        skill_score = min(len(candidate_skills) * 10.0, 100.0)

    # 2. Semantic Similarity Score (0 - 100)
    semantic_score = compute_tfidf_similarity(resume_text, jd_text)

    # 3. Composite Overall Score (60% Skills + 40% Semantic)
    overall = (0.60 * skill_score) + (0.40 * semantic_score)
    overall_score = round(min(100.0, max(0.0, overall)), 1)

    # Status classification
    if overall_score >= 70.0:
        status = "Shortlisted"
    elif overall_score >= 45.0:
        status = "Under Review"
    else:
        status = "Rejected"

    # Transparent Explanation
    explanation_parts = []
    explanation_parts.append(f"Candidate matched {len(matched)} of {len(req_skills_set)} core skills ({skill_score:.0f}% skill coverage).")
    explanation_parts.append(f"Contextual TF-IDF content similarity scored at {semantic_score:.0f}%.")
    if matched:
        explanation_parts.append(f"Key matching strengths: {', '.join(matched[:4])}.")
    if missing:
        explanation_parts.append(f"Primary skill gaps: {', '.join(missing[:4])}.")
    else:
        explanation_parts.append("Candidate demonstrates full coverage of all required job skills!")

    explanation = " ".join(explanation_parts)

    return {
        "match_score": overall_score,
        "skill_score": round(skill_score, 1),
        "semantic_score": round(semantic_score, 1),
        "matched_skills": matched,
        "missing_skills": missing,
        "status": status,
        "explanation": explanation,
        "disclaimer": "This score is an automated decision-support benchmark, not an infallible hiring probability.",
    }
