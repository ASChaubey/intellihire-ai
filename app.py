"""
IntelliHire AI - Smart Resume Screening & Talent Intelligence System
Modern, Beginner-Friendly Streamlit Web Application
Theme: Modern Blue, White, and Light-Purple
"""
import json
import os
import sys
import uuid
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# Setup system path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database import (
    clear_all_records,
    delete_candidate,
    delete_session,
    get_all_sessions,
    get_overall_database_metrics,
    get_session_candidates,
    init_database,
    save_screening_session,
    update_candidate_status,
)
from src.config import (
    APP_NAME,
    APP_SUBTITLE,
    APP_VERSION,
    SAMPLE_JOB_DESCRIPTIONS,
    SCREENING_STATUSES,
    THEME_COLORS,
)
from src.features.consistency_checker import check_resume_consistency
from src.features.interview_generator import generate_interview_questions
from src.features.resume_doctor import diagnose_resume
from src.matching.multi_job_matcher import match_against_multiple_jobs
from src.matching.scoring import evaluate_resume_match
from src.nlp.career_advisor import recommend_careers
from src.nlp.extractor import parse_resume_profile
from src.nlp.jd_analyzer import analyze_job_description
from src.parsers.text_extractor import extract_resume_text
from src.utils.export_helpers import export_ranking_csv, generate_candidate_report

# Page configuration
st.set_page_config(
    page_title=f"{APP_NAME} - Smart Resume Screening",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for Modern Blue, White, and Light-Purple Theme
CUSTOM_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Top Header Bar */
    .hero-header {
        background: linear-gradient(135deg, #2563EB 0%, #4F46E5 50%, #7C3AED 100%);
        color: #FFFFFF;
        padding: 22px 28px;
        border-radius: 12px;
        margin-bottom: 20px;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.15);
    }
    .hero-header h1 {
        font-size: 26px;
        font-weight: 700;
        margin: 0;
        color: #FFFFFF;
    }
    .hero-header p {
        font-size: 14px;
        color: #EDE9FE;
        margin: 4px 0 0 0;
    }
    
    /* Metric Card */
    .kpi-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-top: 4px solid #2563EB;
        border-radius: 10px;
        padding: 16px 20px;
        text-align: center;
        box-shadow: 0 2px 5px rgba(0,0,0,0.03);
    }
    .kpi-card-purple { border-top: 4px solid #7C3AED; }
    .kpi-card-green { border-top: 4px solid #10B981; }
    .kpi-card-amber { border-top: 4px solid #F59E0B; }
    .kpi-value {
        font-size: 26px;
        font-weight: 700;
        color: #0F172A;
        margin: 4px 0;
    }
    .kpi-label {
        font-size: 12px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: #64748B;
    }
    
    /* Content Box */
    .app-box {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.03);
    }
    
    /* Badges */
    .badge {
        display: inline-block;
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        margin: 2px;
    }
    .badge-green { background-color: #D1FAE5; color: #065F46; border: 1px solid #A7F3D0; }
    .badge-red { background-color: #FEE2E2; color: #991B1B; border: 1px solid #FECACA; }
    .badge-purple { background-color: #EDE9FE; color: #6D28D9; border: 1px solid #DDD6FE; }
    .badge-blue { background-color: #DBEAFE; color: #1E40AF; border: 1px solid #BFDBFE; }
    .badge-amber { background-color: #FEF3C7; color: #92400E; border: 1px solid #FDE68A; }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Initialize Database & Session State
init_database()


def init_session():
    if "uploaded_docs" not in st.session_state:
        st.session_state.uploaded_docs = []
    if "current_jd_title" not in st.session_state:
        st.session_state.current_jd_title = "Python Developer"
    if "current_jd_text" not in st.session_state:
        st.session_state.current_jd_text = SAMPLE_JOB_DESCRIPTIONS["Python Developer"]["description"]
    if "screening_results" not in st.session_state:
        st.session_state.screening_results = []
    if "blind_screening" not in st.session_state:
        st.session_state.blind_screening = False
    if "threshold_shortlist" not in st.session_state:
        st.session_state.threshold_shortlist = 55
    if "threshold_review" not in st.session_state:
        st.session_state.threshold_review = 35


init_session()

# Main Header
st.markdown(
    f"""
    <div class="hero-header">
        <h1>💼 {APP_NAME}</h1>
        <p>{APP_SUBTITLE} • Simple, Explainable & AI-Powered Candidate Triage</p>
        <p style="font-size: 12px; margin-top: 6px; color: #C4B5FD;">
            Developed by <b style="color: #FFFFFF;">Ashish Chaubey</b> | 
            <a href="https://github.com/ASChaubey/intellihire-ai" target="_blank" style="color: #FDE68A; text-decoration: none;">⭐ View on GitHub</a>
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# Helper function to load samples
def load_sample_resumes():
    sample_dir = os.path.join(BASE_DIR, "data", "sample_resumes")
    sample_files = [
        "Aarav_Sharma_Python_Dev.pdf",
        "Sneha_Patel_Data_Analyst.pdf",
        "Rohan_Verma_ML_Engineer.pdf",
        "Pooja_Nair_Web_Developer.pdf",
    ]
    loaded = []
    for sf in sample_files:
        fp = os.path.join(sample_dir, sf)
        if os.path.exists(fp):
            doc = extract_resume_text(fp)
            if doc.is_valid:
                loaded.append(doc)
    st.session_state.uploaded_docs = loaded
    return len(loaded)


# ==============================================================================
# SIDEBAR: STREAMLINED 5-PAGE NAVIGATION
# ==============================================================================
with st.sidebar:
    st.markdown("### 💼 IntelliHire AI")
    st.caption("Smart Resume Screener & Talent Intelligence")

    nav = st.radio(
        "Select Feature",
        [
            "🎯 1. Resume Screening & Ranking",
            "🩺 2. AI Resume Doctor & Projects",
            "🗺️ 3. Career Fit, Salary & YouTube Roadmaps",
            "📈 4. Skill Gap & Talent Pool Analytics",
            "❓ 5. AI Interview Question Generator",
        ],
        index=0,
    )

    st.markdown("---")
    st.markdown("#### ⚡ Quick Actions")

    if st.button("Load 4 Sample Resumes", use_container_width=True, type="secondary"):
        c = load_sample_resumes()
        st.success(f"Loaded {c} sample resumes!")
        st.rerun()

    if st.session_state.uploaded_docs:
        st.caption(f"📁 {len(st.session_state.uploaded_docs)} resume(s) loaded")
        if st.button("Clear All Resumes", type="secondary", use_container_width=True):
            st.session_state.uploaded_docs = []
            st.session_state.screening_results = []
            st.rerun()

    st.markdown("---")
    st.caption(f"v{APP_VERSION} • Developed by Ashish Chaubey")
    st.markdown(
        """
        <div style="text-align: center; padding: 6px 0;">
            <a href="https://github.com/ASChaubey/intellihire-ai" target="_blank" style="font-size: 12px; color: #7C3AED; text-decoration: none;">📂 GitHub Repository</a>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==============================================================================
# PAGE 1: RESUME SCREENING & RANKING (CORE ATS)
# ==============================================================================
if nav == "🎯 1. Resume Screening & Ranking":
    st.markdown("### 🎯 Resume Screening, Scoring & Candidate Ranking")
    st.caption("Upload resumes, select target job description, and evaluate candidate match with explainable AI scores.")

    c_upload, c_jd = st.columns([6, 6])

    # Left: Resume Upload & Management
    with c_upload:
        st.markdown("#### 📤 Step 1: Upload Candidate Resumes")
        uploaded_files = st.file_uploader(
            "Upload PDF, DOCX, or TXT Resumes",
            type=["pdf", "docx", "txt"],
            accept_multiple_files=True,
            help="Upload candidate resumes for screening.",
        )
        if uploaded_files:
            added = 0
            for f in uploaded_files:
                if not any(d.filename == f.name for d in st.session_state.uploaded_docs):
                    doc = extract_resume_text(f)
                    if doc.is_valid:
                        st.session_state.uploaded_docs.append(doc)
                        added += 1
            if added > 0:
                st.success(f"Added {added} new resume(s) successfully!")

        if st.session_state.uploaded_docs:
            st.markdown(f"**Loaded Resumes ({len(st.session_state.uploaded_docs)}):**")
            with st.expander("📄 View Uploaded Files List", expanded=False):
                for idx, doc in enumerate(st.session_state.uploaded_docs):
                    col_f1, col_f2 = st.columns([9, 3])
                    with col_f1:
                        st.write(f"📄 **{doc.filename}** ({len(doc.text.split())} words)")
                    with col_f2:
                        if st.button("🗑️", key=f"del_f_{idx}"):
                            st.session_state.uploaded_docs.pop(idx)
                            st.rerun()
        else:
            st.info("💡 Tip: Click **'Load 4 Sample Resumes'** in the left sidebar for an instant demo!")

    # Right: Job Description Selection
    with c_jd:
        st.markdown("#### 📝 Step 2: Target Job Description")
        role_options = list(SAMPLE_JOB_DESCRIPTIONS.keys()) + ["📝 Custom Job Description (Paste Your Own)"]
        selected_role = st.selectbox(
            "Select Pre-Built Job Role or Custom JD:",
            role_options,
            index=0,
        )
        if selected_role == "📝 Custom Job Description (Paste Your Own)":
            st.session_state.current_jd_title = "Custom Job Description"
            custom_input = st.text_area(
                "Paste Custom Job Description:",
                value=st.session_state.current_jd_text if st.session_state.current_jd_title == "Custom Job Description" else "",
                height=160,
                placeholder="Paste the target job description here (skills, responsibilities, tools)...",
            )
            st.session_state.current_jd_text = custom_input
        else:
            role_info = SAMPLE_JOB_DESCRIPTIONS[selected_role]
            st.session_state.current_jd_title = selected_role
            st.session_state.current_jd_text = role_info["description"]

            st.markdown(
                f"""
                <div style="background-color: #F8FAFC; padding: 10px 14px; border-radius: 8px; border: 1px solid #E2E8F0; margin-bottom: 10px;">
                    <b>Fresher Salary:</b> <span style="color: #10B981; font-weight: 700;">{role_info['salary_fresher']}</span> | 
                    <b>Exp:</b> {role_info['experience']}
                </div>
                """,
                unsafe_allow_html=True,
            )

            with st.expander("✏️ View or Edit Job Description Text", expanded=False):
                jd_custom = st.text_area("Underlying JD Text", value=st.session_state.current_jd_text, height=120)
                st.session_state.current_jd_text = jd_custom

    st.markdown("---")

    # Anti-Bias Blind Screening Toggle & Screening Threshold Controls
    col_blind, col_run = st.columns([5, 7])
    with col_blind:
        blind_mode = st.toggle(
            "🕶️ Enable Blind Screening (Anti-Bias Mode)",
            value=st.session_state.blind_screening,
            help="Masks candidate names, emails, and phone numbers in rankings to ensure objective evaluation.",
        )
        st.session_state.blind_screening = blind_mode
    with col_run:
        btn_screen = st.button("🚀 Screen & Rank All Resumes", type="primary", use_container_width=True)

    with st.expander("⚙️ Recruiter Screening Cutoffs & Scoring Settings", expanded=False):
        col_t1, col_t2 = st.columns(2)
        with col_t1:
            st.session_state.threshold_shortlist = st.slider(
                "Shortlist Threshold (High Fit %)",
                min_value=40,
                max_value=85,
                value=int(st.session_state.threshold_shortlist),
                help="Candidates with composite match above this score are Shortlisted for interview.",
            )
        with col_t2:
            st.session_state.threshold_review = st.slider(
                "Under Review Threshold (Eligible %)",
                min_value=20,
                max_value=55,
                value=int(st.session_state.threshold_review),
                help="Candidates between this cutoff and shortlist are marked Under Review.",
            )
        st.caption(
            f"🎯 Current Cutoffs: **Shortlisted** ≥ {st.session_state.threshold_shortlist}% | "
            f"**Under Review** ≥ {st.session_state.threshold_review}% | "
            f"**Low Match** < {st.session_state.threshold_review}%"
        )

    if btn_screen:
        if not st.session_state.uploaded_docs:
            st.warning("Please upload resumes or click 'Load 4 Sample Resumes' in sidebar first.")
        else:
            with st.spinner("Analyzing resumes, matching technical skills, and computing TF-IDF similarity..."):
                jd_analysis = analyze_job_description(st.session_state.current_jd_text)
                req_skills = jd_analysis["required_skills"]
                pref_skills = jd_analysis.get("preferred_skills", [])

                results = []
                for doc in st.session_state.uploaded_docs:
                    profile = parse_resume_profile(doc.text, doc.filename)
                    match_data = evaluate_resume_match(
                        resume_text=doc.text,
                        candidate_profile=profile,
                        jd_text=st.session_state.current_jd_text,
                        required_skills=req_skills,
                        preferred_skills=pref_skills,
                        threshold_shortlist=float(st.session_state.threshold_shortlist),
                        threshold_review=float(st.session_state.threshold_review),
                    )
                    results.append({
                        "name": profile["name"],
                        "email": profile["email"],
                        "filename": doc.filename,
                        "match_score": match_data["match_score"],
                        "skill_score": match_data["skill_score"],
                        "semantic_score": match_data["semantic_score"],
                        "matched_skills": match_data["matched_skills"],
                        "missing_skills": match_data["missing_skills"],
                        "matched_pref": match_data.get("matched_pref", []),
                        "status": match_data["status"],
                        "experience": profile["experience"],
                        "education": profile["education"],
                        "projects": profile["projects"],
                        "explanation": match_data["explanation"],
                        "raw_text": doc.text,
                        "profile": profile,
                    })

                results.sort(key=lambda x: x["match_score"], reverse=True)
                st.session_state.screening_results = results

                # Save session to SQLite database
                session_id = f"SESSION-{str(uuid.uuid4())[:8].upper()}"
                save_screening_session(
                    session_id=session_id,
                    job_title=st.session_state.current_jd_title,
                    job_description=st.session_state.current_jd_text,
                    candidates=results,
                )
                st.success(f"Screening complete! Ranked {len(results)} candidates.")

    # Candidate Ranking Cards
    if st.session_state.screening_results:
        st.markdown("---")
        c_title, c_clear = st.columns([8, 4])
        with c_title:
            st.markdown(f"### 🏆 Ranked Candidates for `{st.session_state.current_jd_title}` ({len(st.session_state.screening_results)})")
        with c_clear:
            if st.button("🗑️ Clear Active Results", type="secondary", use_container_width=True):
                st.session_state.screening_results = []
                st.rerun()

        candidates = st.session_state.screening_results
        shortlist_cutoff = float(st.session_state.get("threshold_shortlist", 55))
        review_cutoff = float(st.session_state.get("threshold_review", 35))

        for rank, c in enumerate(candidates, start=1):
            score = c["match_score"]
            score_color = "#10B981" if score >= shortlist_cutoff else ("#F59E0B" if score >= review_cutoff else "#EF4444")
            display_name = f"Candidate #{rank}" if st.session_state.blind_screening else c["name"]
            display_email = "Hidden (Blind Mode)" if st.session_state.blind_screening else c["email"]

            with st.container():
                st.markdown(
                    f"""
                    <div class="app-box">
                        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                            <div>
                                <h3 style="margin: 0; color: #0F172A;">#{rank} {display_name}</h3>
                                <p style="margin: 3px 0 0 0; color: #64748B; font-size: 13px;">
                                    File: <b>{c['filename']}</b> | Email: <b>{display_email}</b> | Education: <b>{c['education']}</b>
                                </p>
                            </div>
                            <div style="text-align: right; min-width: 140px;">
                                <div style="font-size: 28px; font-weight: 800; color: {score_color};">{score:.1f}%</div>
                                <div style="font-size: 11px; color: #64748B;">Composite Match</div>
                            </div>
                        </div>
                    """,
                    unsafe_allow_html=True,
                )

                st.progress(min(1.0, score / 100.0))

                col_s1, col_s2, col_stat = st.columns([5, 4, 3])
                with col_s1:
                    matched_html = " ".join([f'<span class="badge badge-green">✓ {s.upper()}</span>' for s in c["matched_skills"]]) if c["matched_skills"] else "None"
                    if c.get("matched_pref"):
                        pref_html = " ".join([f'<span class="badge badge-purple">★ {s.upper()} (BONUS)</span>' for s in c["matched_pref"]])
                        matched_html += f"<br><span style='font-size: 12px; color: #6D28D9;'>Preferred:</span> {pref_html}"
                    st.markdown(f"**Matched Skills:** {matched_html}", unsafe_allow_html=True)
                with col_s2:
                    missing_html = " ".join([f'<span class="badge badge-red">✗ {s.upper()}</span>' for s in c["missing_skills"]]) if c["missing_skills"] else "None"
                    st.markdown(f"**Missing Skills:** {missing_html}", unsafe_allow_html=True)
                with col_stat:
                    new_status = st.selectbox(
                        "Candidate Status",
                        SCREENING_STATUSES,
                        index=SCREENING_STATUSES.index(c["status"]) if c["status"] in SCREENING_STATUSES else 1,
                        key=f"status_sel_{rank}",
                    )
                    c["status"] = new_status

                with st.expander("🔍 Explainable AI Rationale (Why this score?)"):
                    st.write(c["explanation"])
                    st.caption(f"Direct Skills Overlap: {c['skill_score']}% • TF-IDF Semantic Similarity: {c['semantic_score']}%")

                st.markdown("</div>", unsafe_allow_html=True)

        # Export & Download Section
        st.markdown("---")
        st.markdown("#### 📥 Export Screening Reports")
        c_exp1, c_exp2 = st.columns(2)
        with c_exp1:
            csv_bytes = export_ranking_csv(candidates)
            st.download_button(
                label="📥 Download Rankings Spreadsheet (CSV)",
                data=csv_bytes,
                file_name="intellihire_candidate_rankings.csv",
                mime="text/csv",
                use_container_width=True,
            )
        with c_exp2:
            c_names = [c["name"] for c in candidates]
            sel_cand = st.selectbox("Select Candidate for Individual Report:", c_names, key="rep_cand_sel")
            target_cand = next(c for c in candidates if c["name"] == sel_cand)
            rep_text = generate_candidate_report(target_cand, st.session_state.current_jd_title)
            st.download_button(
                label=f"📄 Download {sel_cand} Report (.txt)",
                data=rep_text,
                file_name=f"IntelliHire_Report_{sel_cand.replace(' ', '_')}.txt",
                mime="text/plain",
                use_container_width=True,
            )


# ==============================================================================
# PAGE 2: AI RESUME DOCTOR & PROJECT AUDIT
# ==============================================================================
elif nav == "🩺 2. AI Resume Doctor & Projects":
    st.markdown("### 🩺 AI Resume Doctor & Project Quality Audit")
    st.caption("Audits resume structure, evaluates impact metrics, identifies detected projects, and provides actionable improvement tips.")

    if not st.session_state.uploaded_docs:
        st.info("👋 Upload a resume first in '1. Resume Screening' or click 'Load 4 Sample Resumes' in the left sidebar.")
    else:
        doc_names = [d.filename for d in st.session_state.uploaded_docs]
        sel_doc_name = st.selectbox("Select Resume to Diagnose:", doc_names)
        target_doc = next(d for d in st.session_state.uploaded_docs if d.filename == sel_doc_name)
        profile = parse_resume_profile(target_doc.text, target_doc.filename)
        diag = diagnose_resume(target_doc.text, profile)

        st.markdown("<br>", unsafe_allow_html=True)
        col_score, col_feedback = st.columns([4, 8])

        with col_score:
            score = diag["health_score"]
            score_color = "#10B981" if score >= 80 else ("#F59E0B" if score >= 60 else "#EF4444")
            st.markdown(
                f"""
                <div class="app-box" style="text-align: center;">
                    <div class="kpi-label">Resume Health Score</div>
                    <div style="font-size: 46px; font-weight: 800; color: {score_color}; margin: 8px 0;">{score}/100</div>
                    <div style="font-size: 13px; color: #64748B;">Clarity, Structure & Impact</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if diag["missing_sections"]:
                st.markdown("##### ⚠️ Missing Standard Sections:")
                for s in diag["missing_sections"]:
                    st.markdown(f"- ❌ {s}")
            else:
                st.success("All 5 core resume sections present!")

        with col_feedback:
            st.markdown("#### 💡 Prescriptions & Actionable Suggestions")
            for sugg in diag["suggestions"]:
                st.markdown(f"- {sugg}")

            st.markdown("---")
            st.markdown("#### ✅ Detected Strengths")
            for strength in diag["strengths"]:
                st.markdown(f"- ✔️ {strength}")

        # Extracted Projects Section (Consolidated here!)
        st.markdown("---")
        st.markdown(f"#### 💡 Detected Projects in `{sel_doc_name}`")
        projects = profile.get("projects", [])
        if not projects:
            st.info("No projects could be distinctly extracted. Add a clear 'Projects' section with bullet points.")
        else:
            for idx, p in enumerate(projects, start=1):
                with st.container():
                    st.markdown(
                        f"""
                        <div class="app-box">
                            <h4 style="margin: 0; color: #2563EB;">Project #{idx}: {p['name']}</h4>
                            <p style="margin: 6px 0; color: #334155; font-size: 14px;">{p['description']}</p>
                        """,
                        unsafe_allow_html=True,
                    )
                    if p.get("skills"):
                        st.markdown("**Technologies Detected:** " + " ".join([f'<span class="badge badge-purple">{s}</span>' for s in p['skills']]), unsafe_allow_html=True)
                    st.markdown("</div>", unsafe_allow_html=True)


# ==============================================================================
# PAGE 3: CAREER FIT, SALARY & YOUTUBE ROADMAPS (NEW GAME CHANGER!)
# ==============================================================================
elif nav == "🗺️ 3. Career Fit, Salary & YouTube Roadmaps":
    st.markdown("### 🗺️ AI Career Fit, Expected Salary & YouTube Learning Roadmaps")
    st.caption("Discovers which tech jobs you are eligible for, expected fresher/experienced salary, hiring companies, and curated free YouTube courses.")

    # Option 1: From Uploaded Resume, or Option 2: Custom Skills Selection
    if st.session_state.uploaded_docs:
        doc_names = [d.filename for d in st.session_state.uploaded_docs]
        sel_doc_career = st.selectbox("Select Resume to Analyze Career Fit:", doc_names)
        chosen_doc = next(d for d in st.session_state.uploaded_docs if d.filename == sel_doc_career)
        profile = parse_resume_profile(chosen_doc.text, chosen_doc.filename)
        detected_skills = profile.get("skills", [])
    else:
        detected_skills = ["python", "sql"]
        st.info("Upload your resume in '1. Resume Screening' or test with custom skills below:")

    c_s1, c_s2 = st.columns([7, 5])
    with c_s1:
        popular_skills = [
            "python", "html", "css", "javascript", "react", "node.js", "sql",
            "django", "fastapi", "mongodb", "postgresql", "docker", "git",
            "machine learning", "pandas", "excel", "linux", "c++", "java", "selenium",
        ]
        user_skills = st.multiselect(
            "Skills evaluated (Auto-detected from resume or customize):",
            popular_skills,
            default=[s for s in detected_skills if s in popular_skills] or ["python", "sql"],
        )
    with c_s2:
        eng_level = st.selectbox(
            "English Communication Level:",
            ["Moderate / Baat samajh aur bol leta hu", "Basic / Thodi bahut", "Fluent / Professional English"],
            index=0,
        )

    career_matches = recommend_careers(candidate_skills=user_skills, english_level=eng_level)

    st.markdown("---")
    st.markdown(f"#### 🎯 Recommended Career Options Based on Your Skills ({len(career_matches)} Matches)")

    for idx, match in enumerate(career_matches, start=1):
        readiness = match["readiness_score"]
        tier_color = "#10B981" if readiness >= 60 else ("#F59E0B" if readiness >= 30 else "#64748B")

        with st.container():
            st.markdown(
                f"""
                <div class="app-box" style="margin-bottom: 20px;">
                    <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap;">
                        <div>
                            <h3 style="margin: 0; color: #0F172A;">#{idx} {match['role']}</h3>
                            <div style="margin-top: 6px;">
                                <span class="badge" style="background-color: #EDE9FE; color: #6D28D9; font-size: 13px; padding: 4px 12px;">
                                    Category: {match['category']}
                                </span>
                                <span class="badge badge-blue" style="font-size: 13px; padding: 4px 12px;">
                                    Match Readiness: {readiness}%
                                </span>
                            </div>
                        </div>
                        <div style="text-align: right; min-width: 220px; margin-top: 6px;">
                            <div style="font-size: 11px; font-weight: 700; color: #64748B; text-transform: uppercase;">Expected Salary (Fresher)</div>
                            <div style="font-size: 22px; font-weight: 800; color: #10B981;">{match['salary_fresher']}</div>
                            <div style="font-size: 12px; color: #2563EB; font-weight: 600;">{match['salary_experienced']}</div>
                        </div>
                    </div>
                """,
                unsafe_allow_html=True,
            )

            st.progress(min(1.0, readiness / 100.0))

            col_m1, col_m2 = st.columns([6, 6])
            with col_m1:
                st.markdown("##### 🏢 Target Companies Hiring:")
                for comp in match["target_companies"]:
                    st.markdown(f"- 🏛️ {comp}")

                st.markdown("##### 🛠️ Skills Status:")
                matched_str = " ".join([f'<span class="badge badge-green">✓ {s.upper()}</span>' for s in match["matched_skills"]]) if match["matched_skills"] else "None yet"
                st.markdown(f"**Matched Skills:** {matched_str}", unsafe_allow_html=True)

                if match["missing_core_skills"]:
                    missing_str = " ".join([f'<span class="badge badge-red">✗ {s.upper()}</span>' for s in match["missing_core_skills"]])
                    st.markdown(f"**Missing Core Skills:** {missing_str}", unsafe_allow_html=True)

            with col_m2:
                st.markdown("##### 🗺️ Step-by-Step Learning Roadmap:")
                for step in match["learning_roadmap"]:
                    st.markdown(f"**{step}**")

                st.markdown("##### 📺 Best Free YouTube Lectures (Hindi & English):")
                for yt in match["youtube_recommendations"]:
                    yt_url = f"https://www.youtube.com/results?search_query={yt['search_query'].replace(' ', '+')}"
                    st.markdown(
                        f"- 🔴 **[{yt['channel']}]({yt_url})**: *{yt['topic']}* "
                        f"<a href='{yt_url}' target='_blank' style='text-decoration:none; color: #DC2626; font-weight: 600;'>[Open in YouTube ↗]</a>",
                        unsafe_allow_html=True,
                    )

            st.markdown("</div>", unsafe_allow_html=True)


# ==============================================================================
# PAGE 4: SKILL GAP & TALENT POOL ANALYTICS
# ==============================================================================
elif nav == "📈 4. Skill Gap & Talent Pool Analytics":
    st.markdown("### 📈 Skill Gap Analytics & Cohort Distribution")
    st.caption("Visualizes skill coverage across candidate pool, score distributions, and qualification status.")

    db_metrics = get_overall_database_metrics()
    active_screened = len(st.session_state.screening_results)
    shortlist_cut = float(st.session_state.get("threshold_shortlist", 55))
    active_shortlisted = len([c for c in st.session_state.screening_results if c.get("status") == "Shortlisted" or c.get("match_score", 0) >= shortlist_cut])
    active_avg_score = round(sum(c.get("match_score", 0) for c in st.session_state.screening_results) / max(1, active_screened), 1) if active_screened else 0.0

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(f"""<div class="kpi-card"><div class="kpi-label">Active Resumes</div><div class="kpi-value">{len(st.session_state.uploaded_docs)}</div><div style="font-size: 11px; color: #64748B;">Ready for Screening</div></div>""", unsafe_allow_html=True)
    with k2:
        st.markdown(f"""<div class="kpi-card kpi-card-purple"><div class="kpi-label">Lifetime Screened</div><div class="kpi-value">{db_metrics['total_screened'] + active_screened}</div><div style="font-size: 11px; color: #7C3AED;">Across {db_metrics['total_sessions']} Sessions</div></div>""", unsafe_allow_html=True)
    with k3:
        st.markdown(f"""<div class="kpi-card kpi-card-green"><div class="kpi-label">Shortlisted Candidates</div><div class="kpi-value">{active_shortlisted if active_screened else db_metrics['total_shortlisted']}</div><div style="font-size: 11px; color: #10B981;">Score &ge; {int(shortlist_cut)}%</div></div>""", unsafe_allow_html=True)
    with k4:
        st.markdown(f"""<div class="kpi-card kpi-card-amber"><div class="kpi-label">Average Match Score</div><div class="kpi-value">{active_avg_score if active_screened else db_metrics['lifetime_avg_score']}%</div><div style="font-size: 11px; color: #F59E0B;">Candidate Cohort</div></div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if not st.session_state.screening_results:
        st.info("Screen resumes in '1. Resume Screening' to populate interactive charts.")
    else:
        c_chart1, c_chart2 = st.columns([6, 4])
        with c_chart1:
            st.markdown("#### 📊 Candidate Score Distribution")
            scores = [c["match_score"] for c in st.session_state.screening_results]
            names = [c["name"] for c in st.session_state.screening_results]
            fig = px.bar(
                x=names,
                y=scores,
                color=scores,
                color_continuous_scale="Blues",
                labels={"x": "Candidate", "y": "Match Score (%)"},
            )
            fig.update_layout(yaxis=dict(range=[0, 105]), paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)

        with c_chart2:
            st.markdown("#### 🎯 Qualification Status")
            statuses = [c.get("status", "Under Review") for c in st.session_state.screening_results]
            s_counts = pd.Series(statuses).value_counts()
            fig_donut = px.pie(
                values=s_counts.values,
                names=s_counts.index,
                hole=0.55,
                color_discrete_sequence=["#10B981", "#F59E0B", "#EF4444", "#2563EB"],
            )
            fig_donut.update_layout(margin=dict(l=10, r=10, t=20, b=10), paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig_donut, use_container_width=True)


# ==============================================================================
# PAGE 5: AI INTERVIEW QUESTION GENERATOR
# ==============================================================================
elif nav == "❓ 5. AI Interview Question Generator":
    st.markdown("### ❓ AI Interview Question Generator & Anomaly Alerts")
    st.caption("Generates tailored conceptual, technical, and project-based interview questions based on candidate profile.")

    if not st.session_state.uploaded_docs:
        st.info("Please upload resumes or load sample resumes first.")
    else:
        doc_names = [d.filename for d in st.session_state.uploaded_docs]
        sel_doc_q = st.selectbox("Select Candidate for Interview Preparation:", doc_names)
        doc = next(d for d in st.session_state.uploaded_docs if d.filename == sel_doc_q)
        profile = parse_resume_profile(doc.text, doc.filename)

        jd_skills = analyze_job_description(st.session_state.current_jd_text)["required_skills"]
        questions = generate_interview_questions(profile, jd_skills)

        col_q1, col_q2 = st.columns(2)
        with col_q1:
            st.markdown("#### 🧠 Conceptual Questions")
            for q in questions["conceptual"]:
                st.markdown(f"- ❓ **{q}**")

            st.markdown("#### 💻 Technical & Coding Questions")
            for q in questions["technical"]:
                st.markdown(f"- 💻 **{q}**")

        with col_q2:
            st.markdown("#### 🛠️ Project-Specific Questions")
            for q in questions["project"]:
                st.markdown(f"- 🎯 **{q}**")

            st.markdown("---")
            st.markdown("#### ⚠️ Consistency & Verification Alerts")
            alerts = check_resume_consistency(doc.text, profile)
            if alerts:
                for a in alerts:
                    st.warning(f"**{a['type']}**: {a['message']}")
            else:
                st.success("No timeline anomalies or keyword stuffing detected!")
