"""
Composite Candidate Match Scoring and Transparent Explainability Engine.
Blends Calibrated Skill Coverage (65%) and TF-IDF Semantic Relevance (35%).
Provides fair, explainable, and recruiter-friendly candidate evaluations.
"""
from typing import Any, Dict, List, Optional
from .tfidf_matcher import compute_tfidf_similarity


def evaluate_resume_match(
    resume_text: str,
    candidate_profile: Dict[str, Any],
    jd_text: str,
    required_skills: List[str],
    preferred_skills: Optional[List[str]] = None,
    threshold_shortlist: float = 55.0,
    threshold_review: float = 35.0,
) -> Dict[str, Any]:
    """
    Evaluates a candidate resume against a job description with fair, calibrated scoring.

    Args:
        resume_text: Extracted raw text of candidate resume.
        candidate_profile: Extracted profile dictionary with skills, education, etc.
        jd_text: Full text of target Job Description.
        required_skills: List of core required skills for the role.
        preferred_skills: Optional list of nice-to-have / bonus skills.
        threshold_shortlist: Minimum overall score for 'Shortlisted' status (default 55.0%).
        threshold_review: Minimum overall score for 'Under Review' status (default 35.0%).

    Returns:
        Dict containing match_score, skill_score, semantic_score, matched_skills,
        missing_skills, preferred_matched, status, and human-friendly explanation.
    """
    candidate_skills = set(candidate_profile.get("skills", []))
    req_skills_set = set(required_skills or [])
    pref_skills_set = set(preferred_skills or [])

    matched = sorted(list(candidate_skills.intersection(req_skills_set)))
    missing = sorted(list(req_skills_set - candidate_skills))
    matched_pref = sorted(list(candidate_skills.intersection(pref_skills_set)))

    # 1. Calibrated Skill Match Percentage (0 - 100)
    if req_skills_set:
        base_coverage = len(matched) / len(req_skills_set)
        # Soft curve: 50% match maps to ~56%, 70% to ~74%, 85%+ to ~88%+
        raw_skill_score = (base_coverage ** 0.85) * 100.0

        # Bonus for matching preferred / good-to-have competencies (up to +10%)
        pref_bonus = min(10.0, len(matched_pref) * 3.5) if pref_skills_set else 0.0

        # Depth bonus for candidates with broad technical skill profiles (up to +5%)
        extra_skills_count = max(0, len(candidate_skills) - len(matched))
        extra_bonus = min(5.0, extra_skills_count * 0.75)

        skill_score = round(min(100.0, raw_skill_score + pref_bonus + extra_bonus), 1)
    else:
        # If no explicit required skills, evaluate from overall profile richness
        skill_score = round(min(100.0, len(candidate_skills) * 8.0), 1)
        base_coverage = 1.0

    # 2. Calibrated Semantic Similarity Score (0 - 100)
    semantic_score = compute_tfidf_similarity(resume_text, jd_text)

    # 3. Composite Overall Score (65% Skills + 35% Semantic)
    # Skills are prioritized to ensure genuine technical capability is the main driver.
    overall = (0.65 * skill_score) + (0.35 * semantic_score)
    overall_score = round(min(100.0, max(0.0, overall)), 1)

    # 4. Fair Status Classification
    if overall_score >= threshold_shortlist:
        status = "Shortlisted"
    elif overall_score >= threshold_review:
        status = "Under Review"
    else:
        status = "Rejected"

    # 5. Transparent & Actionable Explanation
    explanation_parts = []
    if req_skills_set:
        coverage_pct = round((len(matched) / len(req_skills_set)) * 100.0)
        explanation_parts.append(
            f"Candidate matched {len(matched)} of {len(req_skills_set)} core skills ({coverage_pct}% direct requirement coverage, {skill_score:.0f}% skill index)."
        )
    else:
        explanation_parts.append(f"Candidate demonstrated {len(candidate_skills)} recognized technical skills.")

    explanation_parts.append(f"Contextual TF-IDF content similarity scored at {semantic_score:.0f}%.")

    if matched:
        top_strengths = ", ".join(matched[:5])
        explanation_parts.append(f"Key matching strengths: {top_strengths}.")

    if matched_pref:
        pref_str = ", ".join(matched_pref[:3])
        explanation_parts.append(f"Bonus preferred skills: {pref_str}.")

    if missing:
        top_gaps = ", ".join(missing[:4])
        explanation_parts.append(f"Primary skill gaps to verify: {top_gaps}.")
    else:
        explanation_parts.append("Candidate demonstrates full coverage of all required job skills!")

    if status == "Shortlisted":
        explanation_parts.append("Recommendation: High alignment with position requirements — proceed to interview.")
    elif status == "Under Review":
        explanation_parts.append("Recommendation: Good foundational fit with manageable gaps — qualified for phone/technical screening.")
    else:
        explanation_parts.append("Recommendation: Low alignment with core technical requirements — keep in talent pool for suitable roles.")

    explanation = " ".join(explanation_parts)

    return {
        "match_score": overall_score,
        "skill_score": round(skill_score, 1),
        "semantic_score": round(semantic_score, 1),
        "matched_skills": matched,
        "missing_skills": missing,
        "matched_pref": matched_pref,
        "status": status,
        "explanation": explanation,
        "disclaimer": "This score is an automated decision-support benchmark, not an infallible hiring probability.",
    }
