"""
IntelliHire AI - Smart Resume Screening System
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
        padding: 24px 30px;
        border-radius: 12px;
        margin-bottom: 24px;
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
    .kpi-card-purple {
        border-top: 4px solid #7C3AED;
    }
    .kpi-card-green {
        border-top: 4px solid #10B981;
    }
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


init_session()


# Main Header
st.markdown(
    f"""
    <div class="hero-header">
        <h1>💼 {APP_NAME}</h1>
        <p>{APP_SUBTITLE} • Simple, Explainable & AI-Powered Candidate Triage</p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# SIDEBAR: 10 CLEAN NAVIGATION PAGES
# ==============================================================================
with st.sidebar:
    st.markdown("### 💼 IntelliHire AI")
    st.caption("Recruiter Decision Support System")

    nav = st.radio(
        "Select Page",
        [
            "1. 📊 Dashboard",
            "2. 📤 Upload Resumes",
            "3. 🎯 Resume Screening",
            "4. 🩺 AI Resume Doctor",
            "5. 📉 Skill Gap Analyzer",
            "6. 🕶️ Blind Screening",
            "7. 💡 Project Intelligence",
            "8. ❓ Interview Questions",
            "9. 📜 Screening History",
            "10. 📑 Reports",
        ],
        index=0,
    )

    st.markdown("---")
    st.markdown("#### ⚡ Quick Actions")

    if st.button("Load 4 Sample Resumes", use_container_width=True, type="secondary"):
        sample_dir = os.path.join(BASE_DIR, "data", "sample_resumes")
        sample_files = ["Aarav_Sharma_Python_Dev.pdf", "Sneha_Patel_Data_Analyst.pdf", "Rohan_Verma_ML_Engineer.pdf", "Pooja_Nair_Web_Developer.pdf"]
        loaded = []
        for sf in sample_files:
            fp = os.path.join(sample_dir, sf)
            if os.path.exists(fp):
                doc = extract_resume_text(fp)
                if doc.is_valid:
                    loaded.append(doc)
        st.session_state.uploaded_docs = loaded
        st.success(f"Loaded {len(loaded)} sample resumes (PDF)!")
        st.rerun()

    st.markdown("---")
    st.caption(f"v{APP_VERSION} • SQLite Active")


# ==============================================================================
# PAGE 1: MAIN DASHBOARD
# ==============================================================================
if nav == "1. 📊 Dashboard":
    st.markdown("### 📊 System Overview & Screening Metrics")

    # Metrics from SQLite & Active Session
    db_metrics = get_overall_database_metrics()
    active_screened = len(st.session_state.screening_results)
    active_shortlisted = len([c for c in st.session_state.screening_results if c.get("status") == "Shortlisted" or c.get("match_score", 0) >= 70])
    active_avg_score = round(sum(c.get("match_score", 0) for c in st.session_state.screening_results) / max(1, active_screened), 1) if active_screened else 0.0

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(
            f"""<div class="kpi-card">
                <div class="kpi-label">Resumes Loaded</div>
                <div class="kpi-value">{len(st.session_state.uploaded_docs)}</div>
                <div style="font-size: 11px; color: #64748B;">Ready for Screening</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with k2:
        st.markdown(
            f"""<div class="kpi-card kpi-card-purple">
                <div class="kpi-label">Lifetime Candidates Screened</div>
                <div class="kpi-value">{db_metrics['total_screened'] + active_screened}</div>
                <div style="font-size: 11px; color: #7C3AED;">Across {db_metrics['total_sessions']} Sessions</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with k3:
        st.markdown(
            f"""<div class="kpi-card kpi-card-green">
                <div class="kpi-label">Shortlisted Candidates</div>
                <div class="kpi-value">{active_shortlisted if active_screened else db_metrics['total_shortlisted']}</div>
                <div style="font-size: 11px; color: #10B981;">Score &ge; 70%</div>
            </div>""",
            unsafe_allow_html=True,
        )
    with k4:
        st.markdown(
            f"""<div class="kpi-card">
                <div class="kpi-label">Average Match Score</div>
                <div class="kpi-value">{active_avg_score if active_screened else db_metrics['lifetime_avg_score']}%</div>
                <div style="font-size: 11px; color: #2563EB;">Decision Benchmark</div>
            </div>""",
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Charts & Recent Activity
    c_chart1, c_chart2 = st.columns([6, 4])
    with c_chart1:
        st.markdown("#### 📈 Active Candidates Score Distribution")
        if st.session_state.screening_results:
            scores = [c["match_score"] for c in st.session_state.screening_results]
            names = [c["name"] for c in st.session_state.screening_results]
            fig = px.bar(
                x=names,
                y=scores,
                color=scores,
                color_continuous_scale="Blues",
                labels={"x": "Candidate", "y": "Match Score (%)"},
                title="Match Score by Candidate",
            )
            fig.update_layout(yaxis=dict(range=[0, 105]), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(248, 250, 252, 0.5)")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No resumes screened in active session yet. Go to '2. 📤 Upload Resumes' or click 'Load 4 Sample Resumes' in sidebar.")

    with c_chart2:
        st.markdown("#### 🎯 Qualification Status")
        if st.session_state.screening_results:
            statuses = [c.get("status", "Under Review") for c in st.session_state.screening_results]
            s_counts = pd.Series(statuses).value_counts()
            fig_donut = px.pie(
                values=s_counts.values,
                names=s_counts.index,
                hole=0.5,
                color_discrete_sequence=["#10B981", "#F59E0B", "#EF4444", "#2563EB"],
            )
            fig_donut.update_layout(margin=dict(l=10, r=10, t=20, b=10), paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig_donut, use_container_width=True)
        else:
            st.caption("Status breakdown appears here after screening.")

    # Recent Sessions Table from SQLite
    st.markdown("#### 📜 Recent Screening Sessions (SQLite Database)")
    sessions = get_all_sessions()
    if sessions:
        df_sessions = pd.DataFrame(sessions)[["session_id", "job_title", "total_resumes", "shortlisted_count", "average_score", "created_at"]]
        df_sessions.columns = ["Session ID", "Job Title", "Resumes Screened", "Shortlisted", "Avg Score (%)", "Date & Time"]
        st.dataframe(df_sessions.head(5), use_container_width=True, hide_index=True)
    else:
        st.caption("No historical sessions recorded yet. Screen resumes to build history.")


# ==============================================================================
# PAGE 2: UPLOAD RESUMES
# ==============================================================================
elif nav == "2. 📤 Upload Resumes":
    st.markdown("### 📤 Upload Candidate Resumes")
    st.caption("Upload multiple PDF or DOCX resumes. The system will extract text, skills, and experience automatically.")

    uploaded_files = st.file_uploader(
        "Select PDF or DOCX Resumes",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True,
        help="Upload resumes one by one or in batch.",
    )

    if uploaded_files:
        added_count = 0
        for f in uploaded_files:
            # Prevent duplicate filenames
            if not any(d.filename == f.name for d in st.session_state.uploaded_docs):
                doc = extract_resume_text(f)
                if doc.is_valid:
                    st.session_state.uploaded_docs.append(doc)
                    added_count += 1
                else:
                    st.error(f"❌ {f.name}: {doc.error}")
        if added_count > 0:
            st.success(f"Added {added_count} resume(s) successfully!")

    st.markdown("---")
    st.markdown(f"#### 📋 Currently Uploaded Resumes ({len(st.session_state.uploaded_docs)})")

    if st.session_state.uploaded_docs:
        for idx, doc in enumerate(st.session_state.uploaded_docs):
            c_row1, c_row2, c_row3 = st.columns([5, 4, 3])
            with c_row1:
                st.markdown(f"📄 **{doc.filename}** ({doc.file_size_kb} KB)")
            with c_row2:
                st.caption(f"Readable: {len(doc.text.split())} words")
            with c_row3:
                if st.button("🗑️ Remove", key=f"del_{idx}"):
                    st.session_state.uploaded_docs.pop(idx)
                    st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Clear All Resumes", type="secondary"):
            st.session_state.uploaded_docs = []
            st.rerun()
    else:
        st.info("No resumes uploaded yet. Upload files above or click 'Load 4 Sample Resumes' in the left sidebar.")


# ==============================================================================
# PAGE 3: RESUME SCREENING & JOB ELIGIBILITY
# ==============================================================================
elif nav == "3. 🎯 Resume Screening":
    st.markdown("### 🎯 Smart Resume Screening & Career Fit Finder")
    st.caption("Auto-detects jobs you are eligible for based on your resume, or screen candidates against a selected role.")

    if not st.session_state.uploaded_docs:
        st.info("👋 Pehle resume upload karein (Page '2. 📤 Upload Resumes') ya left sidebar mein **'Load 4 Sample Resumes'** button dabayein!")
    else:
        screening_mode = st.radio(
            "Screening Mode Chunein:",
            [
                "🤖 Auto-Detect Eligible Jobs & Salary (Resume se khud detect karega)",
                "🎯 Target Specific Job Role (Ek specific job role select karke screen karein)",
            ],
            index=0,
            horizontal=True,
        )

        # ----------------------------------------------------------------------
        # MODE 1: AUTO-DETECT ELIGIBLE JOBS FROM RESUME
        # ----------------------------------------------------------------------
        if screening_mode == "🤖 Auto-Detect Eligible Jobs & Salary (Resume se khud detect karega)":
            doc_names = [d.filename for d in st.session_state.uploaded_docs]
            sel_doc_name = st.selectbox("Apna Resume Select Karein:", doc_names)
            chosen_doc = next(d for d in st.session_state.uploaded_docs if d.filename == sel_doc_name)
            profile = parse_resume_profile(chosen_doc.text, chosen_doc.filename)

            # Match against all standard industry jobs
            career_matches = match_against_multiple_jobs(chosen_doc.text, profile)

            st.markdown(
                f"""
                <div class="app-box" style="border-left: 5px solid #2563EB; background-color: #F8FAFC;">
                    <h3 style="margin: 0; color: #0F172A;">
                        🎯 According to your resume, you are eligible for the following jobs:
                    </h3>
                    <p style="margin: 6px 0 0 0; color: #64748B; font-size: 14px;">
                        Candidate: <b>{profile['name']}</b> • Extracted Skills: <b>{len(profile['skills'])} skills detected</b>
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            for idx, m in enumerate(career_matches, start=1):
                score = m["match_score"]
                status_color = "#10B981" if score >= 65 else ("#F59E0B" if score >= 40 else "#64748B")

                with st.container():
                    st.markdown(
                        f"""
                        <div class="app-box" style="margin-bottom: 20px;">
                            <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap;">
                                <div>
                                    <h3 style="margin: 0; color: #0F172A;">#{idx} {m['role']} ({m['title']})</h3>
                                    <div style="margin-top: 6px;">
                                        <span class="badge" style="background-color: #EDE9FE; color: #6D28D9; font-size: 13px; padding: 5px 12px;">
                                            {m['eligibility_verdict']}
                                        </span>
                                        <span class="badge badge-blue" style="font-size: 13px; padding: 5px 12px;">
                                            Required Experience: {m['experience']}
                                        </span>
                                    </div>
                                </div>
                                <div style="text-align: right; min-width: 240px; margin-top: 8px;">
                                    <div style="font-size: 12px; font-weight: 700; color: #64748B; text-transform: uppercase;">Expected Salary Range</div>
                                    <div style="font-size: 20px; font-weight: 800; color: #10B981;">{m['salary_fresher']}</div>
                                    <div style="font-size: 12px; color: #2563EB; font-weight: 600;">Exp: {m['salary_experienced']}</div>
                                    <div style="font-size: 22px; font-weight: 800; color: {status_color}; margin-top: 4px;">{score:.1f}% Match</div>
                                </div>
                            </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    st.progress(min(1.0, score / 100.0))

                    col_m1, col_m2 = st.columns([6, 6])
                    with col_m1:
                        st.markdown("##### 🛠️ Matched Skills (Aapke resume mein ye skills mili):")
                        if m["matched_skills"]:
                            st.markdown(" ".join([f'<span class="badge badge-green">✓ {s.upper()}</span>' for s in m["matched_skills"]]), unsafe_allow_html=True)
                        else:
                            st.caption("No required skills matched.")

                        st.markdown("##### 🚀 Skills to Learn for Higher Package:")
                        if m["missing_skills"]:
                            st.markdown(" ".join([f'<span class="badge badge-red">✗ {s.upper()}</span>' for s in m["missing_skills"]]), unsafe_allow_html=True)
                        else:
                            st.success("Complete skill coverage! No missing skills.")

                    with col_m2:
                        st.markdown("##### 🏢 Target Companies Hiring:")
                        st.info(f"🏛️ **Hiring Companies:** {m['target_companies']}")

                    st.markdown("</div>", unsafe_allow_html=True)

        # ----------------------------------------------------------------------
        # MODE 2: SCREEN ALL RESUMES AGAINST A SPECIFIC ROLE
        # ----------------------------------------------------------------------
        else:
            col_sel1, col_sel2 = st.columns([5, 7])
            with col_sel1:
                selected_role = st.selectbox(
                    "Select Target Job Role:",
                    list(SAMPLE_JOB_DESCRIPTIONS.keys()),
                    index=0,
                )
                role_info = SAMPLE_JOB_DESCRIPTIONS[selected_role]
                st.session_state.current_jd_title = selected_role
                st.session_state.current_jd_text = role_info["description"]

            with col_sel2:
                st.markdown(
                    f"""
                    <div style="background-color: #F8FAFC; padding: 12px 16px; border-radius: 8px; border: 1px solid #E2E8F0; margin-top: 14px;">
                        <b>Selected Role:</b> {role_info['title']}<br>
                        <b>Fresher Salary:</b> <span style="color: #10B981; font-weight: 700;">{role_info['salary_fresher']}</span> | 
                        <b>Experience:</b> {role_info['experience']}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            with st.expander("📝 View or Edit Job Description (Optional)", expanded=False):
                jd_custom = st.text_area("Underlying Job Description Text", value=st.session_state.current_jd_text, height=130)
                st.session_state.current_jd_text = jd_custom

            if st.button("🚀 Screen All Resumes for this Job Role", type="primary", use_container_width=True):
                with st.spinner("Screening all resumes..."):
                    jd_analysis = analyze_job_description(st.session_state.current_jd_text)
                    req_skills = jd_analysis["required_skills"]

                    results = []
                    for doc in st.session_state.uploaded_docs:
                        profile = parse_resume_profile(doc.text, doc.filename)
                        match_data = evaluate_resume_match(
                            resume_text=doc.text,
                            candidate_profile=profile,
                            jd_text=st.session_state.current_jd_text,
                            required_skills=req_skills,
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

                    # Save to SQLite
                    session_id = f"SESSION-{str(uuid.uuid4())[:8].upper()}"
                    save_screening_session(
                        session_id=session_id,
                        job_title=st.session_state.current_jd_title,
                        job_description=st.session_state.current_jd_text,
                        candidates=results,
                    )
                    st.success(f"Screening complete! Saved session `{session_id}` to SQLite.")

            # Ranking Table display
            if st.session_state.screening_results:
                st.markdown("---")
                c_rank_head, c_rank_clear = st.columns([8, 3])
                with c_rank_head:
                    st.markdown("### 🏆 Candidate Rankings (Highest to Lowest Match)")
                with c_rank_clear:
                    if st.button("🗑️ Clear Active Results", type="secondary", use_container_width=True):
                        st.session_state.screening_results = []
                        st.rerun()

                candidates = st.session_state.screening_results
                for rank, c in enumerate(candidates, start=1):
                    with st.container():
                        st.markdown(
                            f"""
                            <div class="app-box">
                                <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                                    <div>
                                        <h4 style="margin: 0; color: #0F172A;">#{rank} {c['name'] if not st.session_state.blind_screening else f'Candidate #{rank}'}</h4>
                                        <p style="margin: 2px 0 0 0; color: #64748B; font-size: 13px;">
                                            File: <b>{c['filename']}</b> | Email: <b>{c['email'] if not st.session_state.blind_screening else 'Hidden (Blind Mode)'}</b>
                                        </p>
                                    </div>
                                    <div style="text-align: right;">
                                        <span style="font-size: 26px; font-weight: 700; color: #2563EB;">{c['match_score']}%</span>
                                        <div style="font-size: 11px; color: #64748B;">Match Score</div>
                                    </div>
                                </div>
                            """,
                            unsafe_allow_html=True,
                        )

                        st.progress(min(1.0, c["match_score"] / 100.0))

                        col_sk1, col_sk2, col_stat = st.columns([5, 4, 3])
                        with col_sk1:
                            matched_html = " ".join([f'<span class="badge badge-green">✓ {s}</span>' for s in c["matched_skills"]]) if c["matched_skills"] else "None"
                            st.markdown(f"**Matched Skills:** {matched_html}", unsafe_allow_html=True)
                        with col_sk2:
                            missing_html = " ".join([f'<span class="badge badge-red">✗ {s}</span>' for s in c["missing_skills"]]) if c["missing_skills"] else "None"
                            st.markdown(f"**Missing Skills:** {missing_html}", unsafe_allow_html=True)
                        with col_stat:
                            new_status = st.selectbox(
                                "Review Status",
                                SCREENING_STATUSES,
                                index=SCREENING_STATUSES.index(c["status"]) if c["status"] in SCREENING_STATUSES else 1,
                                key=f"status_select_{rank}",
                            )
                            c["status"] = new_status

                        with st.expander("🔍 Why did candidate receive this score? (Explainable AI Rationale)"):
                            st.write(c["explanation"])
                            st.caption(f"Direct Skill Score: {c['skill_score']}% • TF-IDF Semantic Score: {c['semantic_score']}%")

                        st.markdown("</div>", unsafe_allow_html=True)
                            <div>
                                <h4 style="margin: 0; color: #0F172A;">#{rank} {c['name'] if not st.session_state.blind_screening else f'Candidate #{rank}'}</h4>
                                <p style="margin: 2px 0 0 0; color: #64748B; font-size: 13px;">
                                    File: <b>{c['filename']}</b> | Email: <b>{c['email'] if not st.session_state.blind_screening else 'Hidden (Blind Mode)'}</b>
                                </p>
                            </div>
                            <div style="text-align: right;">
                                <span style="font-size: 26px; font-weight: 700; color: #2563EB;">{c['match_score']}%</span>
                                <div style="font-size: 11px; color: #64748B;">Match Score</div>
                            </div>
                        </div>
                    """,
                    unsafe_allow_html=True,
                )

                st.progress(min(1.0, c["match_score"] / 100.0))

                col_sk1, col_sk2, col_stat = st.columns([5, 4, 3])
                with col_sk1:
                    matched_html = " ".join([f'<span class="badge badge-green">✓ {s}</span>' for s in c["matched_skills"]]) if c["matched_skills"] else "None"
                    st.markdown(f"**Matched Skills:** {matched_html}", unsafe_allow_html=True)
                with col_sk2:
                    missing_html = " ".join([f'<span class="badge badge-red">✗ {s}</span>' for s in c["missing_skills"]]) if c["missing_skills"] else "None"
                    st.markdown(f"**Missing Skills:** {missing_html}", unsafe_allow_html=True)
                with col_stat:
                    new_status = st.selectbox(
                        "Review Status",
                        SCREENING_STATUSES,
                        index=SCREENING_STATUSES.index(c["status"]) if c["status"] in SCREENING_STATUSES else 1,
                        key=f"status_select_{rank}",
                    )
                    c["status"] = new_status

                with st.expander("🔍 Why did candidate receive this score? (Explainable AI Rationale)"):
                    st.write(c["explanation"])
                    st.caption(f"Direct Skill Score: {c['skill_score']}% • TF-IDF Semantic Score: {c['semantic_score']}%")

                st.markdown("</div>", unsafe_allow_html=True)


# ==============================================================================
# PAGE 4: AI RESUME DOCTOR
# ==============================================================================
elif nav == "4. 🩺 AI Resume Doctor":
    st.markdown("### 🩺 AI Resume Doctor & Quality Audit")
    st.caption("Provides beginner-friendly improvement suggestions, section checks, and formatting recommendations.")

    if not st.session_state.uploaded_docs:
        st.warning("Please upload a resume first to run AI Resume Doctor.")
    else:
        doc_names = [d.filename for d in st.session_state.uploaded_docs]
        selected_doc_name = st.selectbox("Select Resume to Diagnose:", doc_names)
        target_doc = next(d for d in st.session_state.uploaded_docs if d.filename == selected_doc_name)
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
                    <div style="font-size: 42px; font-weight: 800; color: {score_color}; margin: 8px 0;">{score}/100</div>
                    <div style="font-size: 13px; color: #64748B;">Based on structure, clarity & impact</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if diag["missing_sections"]:
                st.markdown("##### ⚠️ Missing Key Sections:")
                for s in diag["missing_sections"]:
                    st.markdown(f"- ❌ {s}")
            else:
                st.success("All 5 core resume sections present!")

        with col_feedback:
            st.markdown("#### 💡 Prescriptions & Actionable Suggestions")
            for sugg in diag["suggestions"]:
                st.markdown(f"- {sugg}")

            st.markdown("---")
            st.markdown("#### ✅ Detected Resume Strengths")
            for strength in diag["strengths"]:
                st.markdown(f"- ✔️ {strength}")


# ==============================================================================
# PAGE 5: SKILL GAP ANALYZER
# ==============================================================================
elif nav == "5. 📉 Skill Gap Analyzer":
    st.markdown("### 📉 Skill Gap Analyzer")
    st.caption("Visually compares the skills required by the job against those found in candidate resumes.")

    if not st.session_state.screening_results:
        st.info("Run screening first in '3. 🎯 Resume Screening' to populate skill gap charts.")
    else:
        candidates = st.session_state.screening_results
        cand_names = [c["name"] for c in candidates]
        selected_cand_name = st.selectbox("Select Candidate for Skill Gap Analysis:", cand_names)
        cand = next(c for c in candidates if c["name"] == selected_cand_name)

        col_g1, col_g2 = st.columns([5, 5])
        with col_g1:
            st.markdown("#### 🛠️ Skill Breakdown")
            st.markdown(f"**Candidate:** `{cand['name']}` | **Match Score:** `{cand['match_score']}%`")

            st.markdown("##### Matched Skills:")
            if cand["matched_skills"]:
                st.markdown(" ".join([f'<span class="badge badge-green">✓ {s.upper()}</span>' for s in cand["matched_skills"]]), unsafe_allow_html=True)
            else:
                st.caption("No required skills matched.")

            st.markdown("##### Missing Skills:")
            if cand["missing_skills"]:
                st.markdown(" ".join([f'<span class="badge badge-red">✗ {s.upper()}</span>' for s in cand["missing_skills"]]), unsafe_allow_html=True)
            else:
                st.success("Zero missing skills! Candidate has complete coverage.")

        with col_g2:
            st.markdown("#### 📊 Skill Distribution Chart")
            fig_gap = go.Figure(data=[go.Pie(
                labels=["Matched Skills", "Missing Skills"],
                values=[len(cand["matched_skills"]), len(cand["missing_skills"])],
                hole=0.6,
                marker=dict(colors=["#10B981", "#EF4444"]),
            )])
            fig_gap.update_layout(margin=dict(l=10, r=10, t=20, b=10), paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig_gap, use_container_width=True)

        st.markdown("---")
        st.markdown("#### 📚 Recommended Learning Suggestions to Close Skill Gaps")
        if cand["missing_skills"]:
            for ms in cand["missing_skills"]:
                st.markdown(f"- **Learn {ms.title()}**: Practice fundamental tutorials and build a mini-project demonstrating {ms.title()} integration.")
        else:
            st.success("Candidate already satisfies all core technical skills for this role!")


# ==============================================================================
# PAGE 6: BLIND SCREENING
# ==============================================================================
elif nav == "6. 🕶️ Blind Screening":
    st.markdown("### 🕶️ Blind Resume Screening (Anti-Bias Mode)")
    st.caption("Eliminates unconscious bias by masking candidate names, emails, and direct contact identifiers.")

    blind_active = st.toggle("Enable Blind Screening Mode", value=st.session_state.blind_screening)
    st.session_state.blind_screening = blind_active

    if blind_active:
        st.success("🕶️ Blind Screening is ACTIVE. Candidate names and contact details are masked throughout screening tables.")
    else:
        st.info("Blind screening is currently disabled. Toggle above to mask candidate personal information.")

    st.markdown(
        """
        <div class="app-box" style="margin-top: 20px;">
            <h4 style="margin: 0; color: #0F172A;">⚖️ Why Blind Screening Matters</h4>
            <p style="color: #64748B; font-size: 14px; margin-top: 6px;">
                Studies show that recruiter perception can be subconsciously influenced by candidate names, gender,
                or background. Blind Screening ensures that candidates are shortlisted strictly on demonstrable
                technical competence, relevant projects, and educational qualifications.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==============================================================================
# PAGE 7: PROJECT INTELLIGENCE
# ==============================================================================
elif nav == "7. 💡 Project Intelligence":
    st.markdown("### 💡 Project Intelligence")
    st.caption("Identifies and highlights projects mentioned in resumes and evaluates their relevance.")

    if not st.session_state.uploaded_docs:
        st.warning("Upload resumes to extract projects.")
    else:
        doc_names = [d.filename for d in st.session_state.uploaded_docs]
        sel_doc = st.selectbox("Select Resume to Inspect Projects:", doc_names)
        doc = next(d for d in st.session_state.uploaded_docs if d.filename == sel_doc)
        profile = parse_resume_profile(doc.text, doc.filename)

        projects = profile.get("projects", [])
        if not projects:
            st.info("No projects could be distinctly extracted from this resume.")
        else:
            st.markdown(f"#### Detected Projects ({len(projects)})")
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
                        st.markdown("**Technologies Used:** " + " ".join([f'<span class="badge badge-purple">{s}</span>' for s in p['skills']]), unsafe_allow_html=True)
                    st.markdown("</div>", unsafe_allow_html=True)


# ==============================================================================
# PAGE 8: INTERVIEW QUESTIONS
# ==============================================================================
elif nav == "8. ❓ Interview Questions":
    st.markdown("### ❓ Local Interview Question Generator")
    st.caption("Generates conceptual, technical, and project-based interview questions tailored to the candidate's skills.")

    if not st.session_state.uploaded_docs:
        st.warning("Upload resumes or load sample resumes first.")
    else:
        doc_names = [d.filename for d in st.session_state.uploaded_docs]
        sel_doc = st.selectbox("Select Candidate for Interview Preparation:", doc_names)
        doc = next(d for d in st.session_state.uploaded_docs if d.filename == sel_doc)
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

            # Consistency Alerts
            st.markdown("---")
            st.markdown("#### ⚠️ Consistency & Verification Alerts")
            alerts = check_resume_consistency(doc.text, profile)
            if alerts:
                for a in alerts:
                    st.warning(f"**{a['type']}**: {a['message']}")
            else:
                st.success("No timeline anomalies or keyword stuffing detected!")


# ==============================================================================
# PAGE 9: SCREENING HISTORY
# ==============================================================================
elif nav == "9. 📜 Screening History":
    st.markdown("### 📜 SQLite Screening History")
    st.caption("View and inspect all past screening runs stored in the local SQLite database.")

    sessions = get_all_sessions()
    if not sessions:
        st.info("No past sessions found in SQLite database.")
    else:
        col_s1, col_s2 = st.columns([8, 3])
        session_options = {f"{s['session_id']} - {s['job_title']} ({s['total_resumes']} Resumes, Avg: {s['average_score']}%)": s["session_id"] for s in sessions}
        with col_s1:
            selected_session_key = st.selectbox("Select Past Screening Session to Inspect:", list(session_options.keys()))
            selected_session_id = session_options[selected_session_key]
        with col_s2:
            st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)
            if st.button("🗑️ Delete This Session", type="secondary", use_container_width=True):
                delete_session(selected_session_id)
                st.success(f"Deleted session {selected_session_id}!")
                st.rerun()

        candidates = get_session_candidates(selected_session_id)
        st.markdown(f"#### Candidates from Session `{selected_session_id}` ({len(candidates)} records)")

        if candidates:
            records = []
            for c in candidates:
                records.append({
                    "Candidate Name": c["candidate_name"],
                    "Resume File": c["filename"],
                    "Match Score": f"{c['match_score']:.1f}%",
                    "Status": c["status"],
                    "Matched Skills": ", ".join(c["matched_skills"]),
                    "Missing Skills": ", ".join(c["missing_skills"]),
                })
            st.dataframe(pd.DataFrame(records), use_container_width=True, hide_index=True)

        st.markdown("---")
        with st.expander("⚠️ Danger Zone: Clear Entire Database History"):
            st.write("This will permanently delete all saved screening sessions and candidate results from the local SQLite database.")
            if st.button("🗑️ Delete All Database Records", type="secondary"):
                clear_all_records()
                st.session_state.screening_results = []
                st.success("All past screening records deleted from SQLite database!")
                st.rerun()


# ==============================================================================
# PAGE 10: REPORTS & EXPORT
# ==============================================================================
elif nav == "10. 📑 Reports":
    st.markdown("### 📑 Reports & Downloads")
    st.caption("Export candidate ranking spreadsheets and individual candidate screening reports.")

    if not st.session_state.screening_results:
        st.info("Please screen resumes first to generate exportable reports.")
    else:
        candidates = st.session_state.screening_results

        col_rep1, col_rep2 = st.columns([6, 6])
        with col_rep1:
            st.markdown("#### 📥 Export Candidate Ranking (CSV)")
            csv_bytes = export_ranking_csv(candidates)
            st.download_button(
                label="Download Ranking Spreadsheet (CSV)",
                data=csv_bytes,
                file_name="intellihire_candidate_rankings.csv",
                mime="text/csv",
                use_container_width=True,
            )

        with col_rep2:
            st.markdown("#### 📄 Export Individual Candidate Report")
            c_names = [c["name"] for c in candidates]
            sel_c = st.selectbox("Select Candidate for Report Download:", c_names)
            chosen_c = next(c for c in candidates if c["name"] == sel_c)
            report_text = generate_candidate_report(chosen_c, st.session_state.current_jd_title)

            st.download_button(
                label=f"Download {sel_c} Report (.txt)",
                data=report_text,
                file_name=f"IntelliHire_Report_{sel_c.replace(' ', '_')}.txt",
                mime="text/plain",
                use_container_width=True,
            )

        st.markdown("---")
        st.markdown("#### 🌐 Multi-Job Comparison for Top Candidate")
        top_cand = candidates[0]
        multi_matches = match_against_multiple_jobs(top_cand["raw_text"], top_cand["profile"])
        df_multi = pd.DataFrame(multi_matches)[["role", "experience", "match_score", "status"]]
        df_multi.columns = ["Job Role", "Experience Level", "Match Score (%)", "Recommendation"]
        st.dataframe(df_multi, use_container_width=True, hide_index=True)
