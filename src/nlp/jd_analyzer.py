"""
Job Description Analyzer.
Extracts required skills, preferred / good-to-have skills, and key competencies from any job description.
Prevents optional skills from artificially inflating the denominator and unfairly penalizing candidates.
"""
import re
from typing import Dict, List
from .extractor import extract_skills


PREFERRED_SECTION_REGEX = re.compile(
    r"(?i)(?:good\s+to\s+have|nice\s+to\s+have|preferred(?:\s+skills|\s+qualifications)?|bonus\s+skills|desirable|plus\s+points?|optional)"
)

REQUIRED_SECTION_REGEX = re.compile(
    r"(?i)(?:required(?:\s+skills|\s+qualifications)?|must\s+have|core\s+skills|technical\s+requirements?|key\s+skills)"
)


def analyze_job_description(jd_text: str) -> Dict[str, List[str]]:
    """
    Extracts required technical skills and optional/good-to-have skills from the provided Job Description.
    """
    if not jd_text or not jd_text.strip():
        return {
            "required_skills": [],
            "preferred_skills": [],
            "all_skills": [],
        }

    all_extracted = extract_skills(jd_text)

    # Check if JD explicitly splits into Required vs Preferred sections
    lines = jd_text.split("\n")
    req_lines = []
    pref_lines = []
    current_mode = "required"  # default to required

    for line in lines:
        l_str = line.strip()
        if not l_str:
            continue
        if PREFERRED_SECTION_REGEX.search(l_str):
            current_mode = "preferred"
            continue
        elif REQUIRED_SECTION_REGEX.search(l_str):
            current_mode = "required"
            continue

        if current_mode == "preferred":
            pref_lines.append(line)
        else:
            req_lines.append(line)

    if pref_lines:
        pref_text = "\n".join(pref_lines)
        pref_skills = extract_skills(pref_text)
        req_text = "\n".join(req_lines)
        req_skills = extract_skills(req_text)

        # Remove preferred skills from required skills if overlap
        req_skills = [s for s in req_skills if s not in pref_skills]

        # If required skills ended up empty, fallback to all_extracted
        if not req_skills:
            req_skills = [s for s in all_extracted if s not in pref_skills]
        if not req_skills:
            req_skills = all_extracted
            pref_skills = []
    else:
        req_skills = all_extracted
        pref_skills = []

    return {
        "required_skills": sorted(list(dict.fromkeys(req_skills))),
        "preferred_skills": sorted(list(dict.fromkeys(pref_skills))),
        "all_skills": all_extracted,
    }
