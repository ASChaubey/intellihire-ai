"""
Automated Test Suite for IntelliHire AI.
Tests document parsing, information extraction, matching, multi-job scoring,
resume doctor, interview questions, consistency alerts, and SQLite persistence.
"""
import os
import unittest
from database import (
    clear_all_records,
    delete_session,
    get_all_sessions,
    get_overall_database_metrics,
    get_session_candidates,
    init_database,
    save_screening_session,
)
from src.features.consistency_checker import check_resume_consistency
from src.features.interview_generator import generate_interview_questions
from src.features.resume_doctor import diagnose_resume
from src.matching.multi_job_matcher import match_against_multiple_jobs
from src.matching.scoring import evaluate_resume_match
from src.matching.tfidf_matcher import compute_tfidf_similarity
from src.nlp.extractor import parse_resume_profile
from src.nlp.jd_analyzer import analyze_job_description
from src.parsers.text_extractor import extract_resume_text


class TestIntelliHireAI(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        init_database()
        cls.sample_dir = os.path.join(os.path.dirname(__file__), "data", "sample_resumes")
        cls.sample_txt = os.path.join(cls.sample_dir, "Aarav_Sharma_Python_Dev.txt")
        cls.sample_pdf = os.path.join(cls.sample_dir, "Aarav_Sharma_Python_Dev.pdf")
        cls.sample_docx = os.path.join(cls.sample_dir, "Aarav_Sharma_Python_Dev.docx")

    def test_text_extractor_formats(self):
        """Test extraction across TXT, PDF, and DOCX."""
        doc_txt = extract_resume_text(self.sample_txt)
        self.assertTrue(doc_txt.is_valid)
        self.assertIn("Python", doc_txt.text)

        if os.path.exists(self.sample_pdf):
            doc_pdf = extract_resume_text(self.sample_pdf)
            self.assertTrue(doc_pdf.is_valid)
            self.assertIn("Python", doc_pdf.text)

        if os.path.exists(self.sample_docx):
            doc_docx = extract_resume_text(self.sample_docx)
            self.assertTrue(doc_docx.is_valid)
            self.assertIn("Python", doc_docx.text)

    def test_profile_extractor(self):
        """Test entity, skill, and project extraction."""
        doc = extract_resume_text(self.sample_txt)
        profile = parse_resume_profile(doc.text, doc.filename)
        self.assertIn("Aarav", profile["name"])
        self.assertIn("@", profile["email"])
        self.assertIn("python", profile["skills"])
        self.assertIn("fastapi", profile["skills"])
        self.assertTrue(len(profile["projects"]) > 0)

    def test_matching_and_scoring(self):
        """Test TF-IDF and skill match scoring."""
        doc = extract_resume_text(self.sample_txt)
        profile = parse_resume_profile(doc.text, doc.filename)
        jd_text = "Looking for a Python Developer with FastAPI, PostgreSQL, and Docker."
        analysis = analyze_job_description(jd_text)

        eval_res = evaluate_resume_match(doc.text, profile, jd_text, analysis["required_skills"])
        self.assertGreater(eval_res["match_score"], 50.0)
        self.assertIn("python", eval_res["matched_skills"])
        self.assertEqual(eval_res["status"], "Shortlisted")

    def test_multi_job_matching(self):
        """Test comparing one resume against 4 standard jobs."""
        doc = extract_resume_text(self.sample_txt)
        profile = parse_resume_profile(doc.text, doc.filename)
        multi_matches = match_against_multiple_jobs(doc.text, profile)
        self.assertEqual(len(multi_matches), 4)
        # Top role for Aarav should be Python Developer
        self.assertEqual(multi_matches[0]["role"], "Python Developer")

    def test_resume_doctor(self):
        """Test resume diagnostics and suggestions."""
        doc = extract_resume_text(self.sample_txt)
        profile = parse_resume_profile(doc.text, doc.filename)
        doctor_res = diagnose_resume(doc.text, profile)
        self.assertGreaterEqual(doctor_res["health_score"], 60)
        self.assertTrue(len(doctor_res["strengths"]) > 0)

    def test_interview_question_generator(self):
        """Test template-based question generation."""
        doc = extract_resume_text(self.sample_txt)
        profile = parse_resume_profile(doc.text, doc.filename)
        questions = generate_interview_questions(profile, ["python", "sql"])
        self.assertTrue(len(questions["conceptual"]) > 0)
        self.assertTrue(len(questions["technical"]) > 0)
        self.assertTrue(len(questions["project"]) > 0)

    def test_consistency_checker(self):
        """Test detection of consistency alerts."""
        doc = extract_resume_text(self.sample_txt)
        profile = parse_resume_profile(doc.text, doc.filename)
        alerts = check_resume_consistency(doc.text, profile)
        self.assertIsInstance(alerts, list)

    def test_sqlite_persistence(self):
        """Test saving, retrieving, and deleting screening sessions in SQLite."""
        import uuid
        session_id = f"test-{uuid.uuid4().hex[:6]}"
        candidates = [{
            "name": "Aarav Sharma",
            "filename": "Aarav.pdf",
            "match_score": 88.5,
            "status": "Shortlisted",
            "matched_skills": ["python", "docker"],
            "missing_skills": ["aws"],
            "experience": "2 Years",
            "education": "B.Tech",
            "explanation": "Strong Python candidate."
        }]
        save_screening_session(session_id, "Python Developer", "Sample JD", candidates)

        sessions = get_all_sessions()
        self.assertTrue(any(s["session_id"] == session_id for s in sessions))

        cands = get_session_candidates(session_id)
        self.assertEqual(len(cands), 1)
        self.assertEqual(cands[0]["candidate_name"], "Aarav Sharma")

        metrics = get_overall_database_metrics()
        self.assertGreaterEqual(metrics["total_sessions"], 1)

        # Test deleting session
        delete_session(session_id)
        cands_after = get_session_candidates(session_id)
        self.assertEqual(len(cands_after), 0)


if __name__ == "__main__":
    unittest.main()
