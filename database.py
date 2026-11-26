"""
SQLite Database Layer for IntelliHire AI.
Persists screening sessions, candidate evaluations, manual status updates,
and history across application reloads.
"""
import json
import os
import sqlite3
from datetime import datetime
from typing import Any, Dict, List, Optional


def get_db_path() -> str:
    """Returns absolute path to the SQLite database file."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)
    return os.path.join(data_dir, "intellihire.db")


def init_database():
    """Initializes SQLite database tables if not already present."""
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Table 1: Screening Sessions
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS screening_sessions (
        session_id TEXT PRIMARY KEY,
        job_title TEXT NOT NULL,
        job_description TEXT NOT NULL,
        total_resumes INTEGER DEFAULT 0,
        shortlisted_count INTEGER DEFAULT 0,
        average_score REAL DEFAULT 0.0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Table 2: Candidate Screenings
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS candidate_results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT,
        candidate_name TEXT,
        filename TEXT NOT NULL,
        match_score REAL NOT NULL,
        status TEXT DEFAULT 'Under Review',
        matched_skills TEXT,     -- JSON array
        missing_skills TEXT,     -- JSON array
        experience_info TEXT,
        education_info TEXT,
        explanation TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (session_id) REFERENCES screening_sessions(session_id)
    )
    """)

    conn.commit()
    conn.close()


def save_screening_session(
    session_id: str,
    job_title: str,
    job_description: str,
    candidates: List[Dict[str, Any]],
):
    """Saves a complete screening run with all candidate rankings into SQLite."""
    init_database()
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    total_resumes = len(candidates)
    shortlisted = len([c for c in candidates if c.get("status") == "Shortlisted" or c.get("match_score", 0) >= 70])
    avg_score = round(sum(c.get("match_score", 0) for c in candidates) / max(1, total_resumes), 1)

    # Insert or update session
    cursor.execute("""
    INSERT OR REPLACE INTO screening_sessions (session_id, job_title, job_description, total_resumes, shortlisted_count, average_score, created_at)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (session_id, job_title, job_description, total_resumes, shortlisted, avg_score, datetime.now().isoformat()))

    # Insert candidate records
    for c in candidates:
        cursor.execute("""
        INSERT INTO candidate_results (
            session_id, candidate_name, filename, match_score, status,
            matched_skills, missing_skills, experience_info, education_info, explanation
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            session_id,
            c.get("name", "Candidate"),
            c.get("filename", "resume.pdf"),
            float(c.get("match_score", 0)),
            c.get("status", "Under Review"),
            json.dumps(c.get("matched_skills", [])),
            json.dumps(c.get("missing_skills", [])),
            str(c.get("experience", "Not Available")),
            str(c.get("education", "Not Available")),
            c.get("explanation", ""),
        ))

    conn.commit()
    conn.close()


def update_candidate_status(candidate_id: int, new_status: str):
    """Allows recruiter to manually update a candidate's screening status."""
    init_database()
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("UPDATE candidate_results SET status = ? WHERE id = ?", (new_status, candidate_id))
    conn.commit()
    conn.close()


def get_all_sessions() -> List[Dict[str, Any]]:
    """Retrieves all past screening sessions for history and dashboards."""
    init_database()
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM screening_sessions ORDER BY created_at DESC")
    rows = cursor.fetchall()
    sessions = [dict(r) for r in rows]
    conn.close()
    return sessions


def get_session_candidates(session_id: str) -> List[Dict[str, Any]]:
    """Retrieves all candidates evaluated under a specific screening session."""
    init_database()
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM candidate_results WHERE session_id = ? ORDER BY match_score DESC", (session_id,))
    rows = cursor.fetchall()
    candidates = []
    for r in rows:
        d = dict(r)
        d["matched_skills"] = json.loads(d["matched_skills"]) if d.get("matched_skills") else []
        d["missing_skills"] = json.loads(d["missing_skills"]) if d.get("missing_skills") else []
        candidates.append(d)
    conn.close()
    return candidates


def get_overall_database_metrics() -> Dict[str, Any]:
    """Retrieves lifetime statistics across all screenings."""
    init_database()
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*), SUM(total_resumes), AVG(average_score) FROM screening_sessions")
    s_row = cursor.fetchone()
    total_sessions = s_row[0] or 0
    total_screened = s_row[1] or 0
    lifetime_avg_score = round(s_row[2] or 0.0, 1)

    cursor.execute("SELECT COUNT(*) FROM candidate_results WHERE status = 'Shortlisted'")
    shortlisted_row = cursor.fetchone()
    total_shortlisted = shortlisted_row[0] or 0

    conn.close()
    return {
        "total_sessions": total_sessions,
        "total_screened": total_screened,
        "total_shortlisted": total_shortlisted,
        "lifetime_avg_score": lifetime_avg_score,
    }


def delete_session(session_id: str):
    """Deletes a screening session and all its associated candidate results."""
    init_database()
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM candidate_results WHERE session_id = ?", (session_id,))
    cursor.execute("DELETE FROM screening_sessions WHERE session_id = ?", (session_id,))
    conn.commit()
    conn.close()


def delete_candidate(candidate_id: int):
    """Deletes a single candidate evaluation record by ID."""
    init_database()
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM candidate_results WHERE id = ?", (candidate_id,))
    conn.commit()
    conn.close()


def clear_all_records():
    """Deletes all sessions and candidate screening records from SQLite."""
    init_database()
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM candidate_results")
    cursor.execute("DELETE FROM screening_sessions")
    conn.commit()
    conn.close()
