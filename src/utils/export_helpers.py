"""
Export and Report Helpers for IntelliHire AI.
Generates CSV spreadsheets and formatted text/markdown screening reports.
"""
from datetime import datetime
from typing import Any, Dict, List
import pandas as pd


def export_ranking_csv(candidates: List[Dict[str, Any]]) -> bytes:
    """Exports candidate ranking list to CSV bytes."""
    if not candidates:
        return b""

    records = []
    for idx, c in enumerate(candidates, start=1):
        records.append({
            "Rank": idx,
            "Candidate Name": c.get("name", "Candidate"),
            "Resume File": c.get("filename", "resume.pdf"),
            "Match Score (%)": f"{c.get('match_score', 0):.1f}%",
            "Screening Status": c.get("status", "Under Review"),
            "Matched Skills": ", ".join(c.get("matched_skills", [])),
            "Missing Skills": ", ".join(c.get("missing_skills", [])),
            "Experience": c.get("experience", "Not Available"),
            "Education": c.get("education", "Not Available"),
            "Email": c.get("email", "Not Available"),
        })

    df = pd.DataFrame(records)
    return df.to_csv(index=False).encode("utf-8")


def generate_candidate_report(candidate: Dict[str, Any], job_title: str) -> str:
    """Generates an individual candidate screening summary report."""
    name = candidate.get("name", "Candidate")
    score = candidate.get("match_score", 0)
    status = candidate.get("status", "Under Review")
    matched = ", ".join(candidate.get("matched_skills", [])) or "None"
    missing = ", ".join(candidate.get("missing_skills", [])) or "None"
    explanation = candidate.get("explanation", "No explanation available.")

    report = f"""================================================================
INTELLIHIRE AI - CANDIDATE SCREENING REPORT
================================================================
Generated On: {datetime.now().strftime("%Y-%m-%d %H:%M")}
Target Job Role: {job_title}
----------------------------------------------------------------
Candidate Name: {name}
Resume File: {candidate.get('filename', 'Unknown')}
Match Score: {score:.1f}%
Screening Status: {status}
Contact Email: {candidate.get('email', 'Not Available')}
Recorded Education: {candidate.get('education', 'Not Available')}
Recorded Experience: {candidate.get('experience', 'Not Available')}
----------------------------------------------------------------
MATCHED SKILLS:
{matched}

MISSING SKILLS:
{missing}
----------------------------------------------------------------
AI SCREENING EXPLANATION:
{explanation}
----------------------------------------------------------------
NOTE: This report is an AI decision-support document to assist human
recruiters and does not make autonomous employment decisions.
================================================================
"""
    return report
