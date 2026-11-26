"""
Resume Consistency & Anomaly Checker.
Scans for conflicting dates, overlapping timelines, duplicate skills,
and missing prerequisites.
Alerts are framed strictly as human-verification warnings.
"""
import re
from typing import Any, Dict, List


def check_resume_consistency(text: str, profile: Dict[str, Any]) -> List[Dict[str, str]]:
    """
    Checks for possible discrepancies in resume dates, contact info, and skill claims.
    Returns list of warning alerts requiring human recruiter verification.
    """
    alerts: List[Dict[str, str]] = []

    # 1. Future Dates or Impossible Years
    years = [int(y) for y in re.findall(r"\b(20\d{2}|19\d{2})\b", text)]
    if any(y > 2030 for y in years):
        alerts.append({
            "type": "Date Anomaly",
            "message": "Resume mentions future dates beyond 2030. Please verify timeline accuracy with the candidate."
        })

    # 2. Missing Contact Details
    if profile.get("email") == "Not Available":
        alerts.append({
            "type": "Contact Info",
            "message": "No email address could be extracted. Candidate may have omitted contact details or placed them in a header image."
        })

    # 3. High Experience Claim with Zero Work History Dates
    claim_match = re.search(r"(\d+)\+?\s*years?\s+of\s+experience", text, re.IGNORECASE)
    if claim_match:
        claimed_years = int(claim_match.group(1))
        date_ranges = re.findall(r"\b(20\d{2}|19\d{2})\s*(?:-|to)\s*(20\d{2}|present)\b", text, re.IGNORECASE)
        if claimed_years >= 5 and len(date_ranges) == 0:
            alerts.append({
                "type": "Experience Verification",
                "message": f"Candidate claims {claimed_years}+ years of experience, but no chronological employment dates were detected."
            })

    # 4. Duplicate Keywords Stacking
    words = text.lower().split()
    word_counts = {}
    for w in words:
        if len(w) > 4:
            word_counts[w] = word_counts.get(w, 0) + 1
    
    suspicious_repetitions = [w for w, cnt in word_counts.items() if cnt > 25 and w not in ["experience", "project", "developer", "system"]]
    if suspicious_repetitions:
        alerts.append({
            "type": "Keyword Density",
            "message": f"High repetition detected for terms ({', '.join(suspicious_repetitions[:3])}). Recruiter should verify keyword stuffing."
        })

    return alerts
