"""
Smart Resume Information Extractor.
Extracts: Candidate Name, Email, Education, Technical Skills, Projects, and Experience.
When info is absent, honestly returns 'Not Available'.
"""
import re
from typing import Any, Dict, List, Optional
from .skills_db import MASTER_SKILLS, normalize_skill


# Regular expressions for Email and Contact
EMAIL_PATTERN = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b")
PHONE_PATTERN = re.compile(r"(?:(?:\+?\d{1,3}[-.\s]?)?(?:\(?\d{2,4}\)?[-.\s]?)?\d{3,4}[-.\s]?\d{3,4})")

# Standard Degree keywords
DEGREE_KEYWORDS = [
    (r"\b(?:ph\.?d|doctorate)\b", "Ph.D. / Doctorate"),
    (r"\b(?:m\.?tech|master\s+of\s+technology)\b", "M.Tech"),
    (r"\b(?:m\.?s\.?|master\s+of\s+science)\b", "M.S."),
    (r"\b(?:mca|master\s+of\s+computer\s+applications)\b", "MCA"),
    (r"\b(?:mba)\b", "MBA"),
    (r"\b(?:b\.?tech|bachelor\s+of\s+technology)\b", "B.Tech"),
    (r"\b(?:b\.?e\.?|bachelor\s+of\s+engineering)\b", "B.E."),
    (r"\b(?:b\.?s\.?|bachelor\s+of\s+science)\b", "B.S."),
    (r"\b(?:bca)\b", "BCA"),
    (r"\b(?:bachelor['’]s|bachelor\s+degree)\b", "Bachelor's Degree"),
    (r"\b(?:diploma)\b", "Diploma"),
]

# Experience patterns
EXPERIENCE_YEARS_PATTERN = re.compile(
    r"(?:(?:over|more\s+than|\+)?\s*(\d+(?:\.\d+)?)\s*\+?\s*(?:years?|yrs?)(?:\s+of)?\s+(?:experience|hands-on\s+experience|work\s+experience))",
    re.IGNORECASE,
)


def extract_candidate_name(text: str, filename: str = "") -> str:
    """Extracts candidate full name using top lines heuristics."""
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    blacklist = [
        "resume", "curriculum", "vitae", "cv", "email", "phone", "profile",
        "summary", "skills", "experience", "education", "page", "contact"
    ]
    for line in lines[:6]:
        # Discard lines with emails or numbers
        if EMAIL_PATTERN.search(line) or any(char.isdigit() for char in line) or "@" in line:
            continue
        cleaned = re.sub(r"[^a-zA-Z\s\.]", "", line).strip()
        words = cleaned.split()
        if 2 <= len(words) <= 4:
            if not any(w.lower() in blacklist for w in words):
                return " ".join(words).title()

    # Fallback to filename
    stem = filename.rsplit(".", 1)[0]
    cleaned_stem = re.sub(r"[-_]", " ", stem)
    cleaned_stem = re.sub(r"(?i)\b(resume|cv|profile)\b", "", cleaned_stem).strip()
    return cleaned_stem.title() if cleaned_stem else "Not Available"


def extract_email(text: str) -> str:
    """Extracts first valid email address."""
    match = EMAIL_PATTERN.search(text)
    return match.group(0).lower() if match else "Not Available"


def extract_education(text: str) -> str:
    """Identifies degrees mentioned in resume."""
    found = []
    for pat, label in DEGREE_KEYWORDS:
        if re.search(pat, text, re.IGNORECASE):
            found.append(label)
    return ", ".join(dict.fromkeys(found)) if found else "Not Available"


def extract_experience(text: str) -> str:
    """Extracts years of experience if explicitly mentioned or estimated."""
    match = EXPERIENCE_YEARS_PATTERN.search(text)
    if match:
        return f"{match.group(1)} Years (Claimed)"
    
    # Date range estimation
    dates = re.findall(r"\b(20\d{2}|19\d{2})\s*(?:-|to|–)\s*(20\d{2}|present|current)\b", text, re.IGNORECASE)
    if dates:
        return f"~{len(dates) * 1.5:.0f} Years (Estimated from {len(dates)} job roles)"

    return "Fresher / Not Available"


def extract_skills(text: str) -> List[str]:
    """Matches text against the master technical skills database."""
    text_lower = text.lower()
    found: set = set()

    for skill in MASTER_SKILLS:
        s_clean = skill.strip()
        if not s_clean:
            continue
        start_bound = r"(?:^|[\s,;/()\[\]{}–—-])" if not s_clean[0].isalnum() else r"\b"
        end_bound = r"(?:$|[\s,;/()\[\]{}–—-])" if not s_clean[-1].isalnum() else r"\b"
        pat = rf"{start_bound}{re.escape(s_clean)}{end_bound}"

        if re.search(pat, text_lower, re.IGNORECASE):
            found.add(normalize_skill(s_clean))

    return sorted(list(found))


def extract_projects(text: str) -> List[Dict[str, Any]]:
    """Identifies key projects mentioned in the resume."""
    projects: List[Dict[str, Any]] = []
    lines = text.split("\n")
    in_project_section = False
    current_proj_title = ""
    current_proj_bullets = []

    for line in lines:
        l_trim = line.strip()
        if not l_trim:
            continue

        if re.search(r"^(?:projects|academic\s+projects|key\s+projects|personal\s+projects)\b", l_trim, re.IGNORECASE):
            in_project_section = True
            continue

        if in_project_section and re.search(r"^(?:experience|education|skills|certifications|awards)\b", l_trim, re.IGNORECASE):
            in_project_section = False
            break

        if in_project_section:
            # Check if line looks like a title
            if not l_trim.startswith(("-", "*", "•")) and len(l_trim) < 60 and not l_trim.endswith("."):
                if current_proj_title:
                    projects.append({
                        "name": current_proj_title,
                        "description": " ".join(current_proj_bullets),
                        "skills": extract_skills(current_proj_title + " " + " ".join(current_proj_bullets))
                    })
                    current_proj_bullets = []
                current_proj_title = l_trim
            else:
                current_proj_bullets.append(l_trim)

    if current_proj_title:
        projects.append({
            "name": current_proj_title,
            "description": " ".join(current_proj_bullets),
            "skills": extract_skills(current_proj_title + " " + " ".join(current_proj_bullets))
        })

    # If no structured project section was found, find bullet points mentioning 'project' or 'built' or 'developed'
    if not projects:
        for line in lines:
            if re.search(r"\b(?:built|developed|created|designed|implemented)\b", line, re.IGNORECASE) and len(line) > 30:
                projects.append({
                    "name": line[:50] + "...",
                    "description": line,
                    "skills": extract_skills(line)
                })
                if len(projects) >= 3:
                    break

    return projects[:5]


def parse_resume_profile(text: str, filename: str = "") -> Dict[str, Any]:
    """Master extraction function generating a complete candidate profile."""
    name = extract_candidate_name(text, filename)
    email = extract_email(text)
    education = extract_education(text)
    experience = extract_experience(text)
    skills = extract_skills(text)
    projects = extract_projects(text)

    return {
        "name": name,
        "email": email,
        "education": education,
        "experience": experience,
        "skills": skills,
        "projects": projects,
        "word_count": len(text.split()),
    }
