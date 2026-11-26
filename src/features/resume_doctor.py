"""
AI Resume Doctor.
Audits resume structure, completeness, missing sections, project clarity,
and offers practical, beginner-friendly improvement suggestions.
"""
import re
from typing import Any, Dict, List


def diagnose_resume(text: str, profile: Dict[str, Any]) -> Dict[str, Any]:
    """
    Performs a diagnostic check on a candidate's resume and provides actionable advice.
    """
    suggestions: List[str] = []
    strengths: List[str] = []
    missing_sections: List[str] = []
    health_score = 100

    text_lower = text.lower()

    # 1. Check Standard Sections
    sections = {
        "Professional Summary": r"\b(?:summary|objective|profile|about\s+me)\b",
        "Technical Skills": r"\b(?:skills|technologies|technical\s+expertise|competencies)\b",
        "Work Experience": r"\b(?:experience|employment|work\s+history|internships?)\b",
        "Education": r"\b(?:education|academic|qualifications?)\b",
        "Projects": r"\b(?:projects|key\s+projects|academic\s+projects)\b",
    }

    for sec_name, pattern in sections.items():
        if not re.search(pattern, text_lower):
            missing_sections.append(sec_name)
            health_score -= 10
            suggestions.append(f"Add a dedicated **'{sec_name}'** section with clear bold headings.")
        else:
            strengths.append(f"Includes clearly identifiable '{sec_name}' section.")

    # 2. Check Contact Information
    if profile.get("email") == "Not Available":
        health_score -= 15
        suggestions.append("⚠️ Professional email address is missing or couldn't be detected at the top.")
    else:
        strengths.append(f"Valid contact email detected ({profile['email']}).")

    # 3. Check Action Verbs in Experience / Projects
    action_verbs = ["developed", "built", "designed", "implemented", "optimized", "managed", "created", "led", "automated"]
    found_verbs = [v for v in action_verbs if v in text_lower]
    if len(found_verbs) < 3:
        health_score -= 10
        suggestions.append("Use strong action verbs (e.g. *'Architected'*, *'Implemented'*, *'Automated'*) at the beginning of each project bullet point.")
    else:
        strengths.append(f"Good use of action-oriented verbs ({', '.join(found_verbs[:3])}).")

    # 4. Check Metrics / Quantifiable Impact
    has_metrics = bool(re.search(r"\b\d+%\b|\b\$\d+|\b\d+\s*(?:users|clients|records|requests|ms)\b", text_lower))
    if not has_metrics:
        health_score -= 10
        suggestions.append("Quantify your achievements! (e.g., *'Improved latency by 25%'* or *'Handled 5,000+ monthly active users'*).")
    else:
        strengths.append("Contains measurable impact and metrics (percentages or numbers).")

    # 5. Length & Word Count Check
    wc = profile.get("word_count", 0)
    if wc < 150:
        health_score -= 15
        suggestions.append(f"Resume is very brief ({wc} words). Aim for 300 - 600 words for an entry-level candidate to provide sufficient technical depth.")
    elif wc > 1000:
        suggestions.append(f"Resume is quite long ({wc} words). For early-career roles, keep your resume focused to 1-2 pages maximum.")
    else:
        strengths.append(f"Well-balanced document length ({wc} words).")

    # 6. Check GitHub / LinkedIn links
    if "github.com" not in text_lower and "linkedin.com" not in text_lower:
        suggestions.append("Add links to your active GitHub profile and LinkedIn to boost credibility with technical recruiters.")
    else:
        strengths.append("Includes online professional profile links (GitHub / LinkedIn).")

    health_score = max(30, min(100, health_score))

    return {
        "health_score": health_score,
        "missing_sections": missing_sections,
        "strengths": strengths,
        "suggestions": suggestions,
    }
