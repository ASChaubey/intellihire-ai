# 💼 IntelliHire AI – Smart Resume Screening System

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/deploy?repository=ASChaubey/intellihire-ai&branch=main&mainModule=app.py)

🚀 **1-Click Launch on Streamlit Cloud:** [Deploy App on Streamlit Cloud](https://share.streamlit.io/deploy?repository=ASChaubey/intellihire-ai&branch=main&mainModule=app.py)

A modern, beginner-friendly, and explainable AI-powered Resume Screening & Talent Intelligence System built with **Python, Streamlit, Scikit-Learn (TF-IDF), SQLite, and Plotly**.

Designed specifically for recruiters and students to demonstrate in **BTech Minor / Major Projects, College Viva, and Technical Interviews**.

---

## 🌟 Key Highlights & Features

1. **Dashboard**: Live lifetime metrics from SQLite, candidate score distribution bar chart, qualification status donut chart, and recent screening history.
2. **Resume Ingestion**: Upload multiple PDF, DOCX, and TXT resumes with file validation, size limits, and 1-click removal.
3. **Job Description Input**: 4 built-in industry sample JDs (*Python Developer, Data Analyst, Machine Learning Engineer, Web Developer*) or custom JD entry.
4. **Smart Information Extraction**: Extracts Candidate Name, Email, Degrees, Experience, Technical Skills, and Projects with honest *"Not Available"* fallbacks.
5. **AI Matching & Scoring**: Combines **Direct Skill Coverage (60%)** and **TF-IDF Semantic Cosine Similarity (40%)** with plain-English explainable rationales.
6. **Candidate Ranking**: Sorts candidates highest to lowest; allows recruiters to manually update candidate screening status (*Shortlisted, Under Review, Rejected*).
7. **AI Resume Doctor**: Audits resume quality, checks for 5 core sections, calculates a **Resume Health Score (0-100)**, and provides practical improvements.
8. **Skill Gap Analyzer**: Visual donut charts comparing matched vs missing skills, plus actionable learning suggestions.
9. **Blind Screening (Anti-Bias Mode)**: One-click privacy toggle to mask candidate names and contact details to prevent unconscious bias.
10. **Project Intelligence**: Identifies candidate projects, extracts technologies used, and assesses relevance to the target job.
11. **Multi-Job Matching**: Benchmarks a single resume across 4 different job profiles to discover where the candidate fits best.
12. **Interview Question Generator**: Generates relevant technical, conceptual, and project-based questions using a built-in template engine (no paid API required!).
13. **Consistency & Anomaly Alerts**: Flags timeline inconsistencies, future dates, or keyword stuffing for human verification.
14. **Reports & Exports**: One-click download of candidate rankings (CSV) and individual candidate analysis reports (.txt).
15. **SQLite Database**: Automatically saves sessions and candidate results to `data/intellihire.db`.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A["Uploaded Resumes (PDF, DOCX, TXT)"] --> B["Document Parsers & Cleaners"]
    B --> C["NLP Information Extractor"]
    C --> D["Candidate Profile (Name, Email, Skills, Projects)"]
    
    E["Job Description (Sample or Custom)"] --> F["JD Skill Analyzer"]
    F --> G["Target Required Skills"]
    
    D & G --> H["Matching Engine"]
    H --> I["TF-IDF & Cosine Similarity (40%)"]
    H --> J["Direct Skill Coverage (60%)"]
    
    I & J --> K["Composite Score & Status Triage"]
    K --> L["SQLite Database Persistence"]
    L --> M["10-Page Streamlit Web Dashboard"]
    M --> N["AI Resume Doctor & Interview Generator"]
    M --> O["Skill Gap & Multi-Job Benchmarking"]
    M --> P["CSV & TXT Report Exporters"]
```

---

## 📁 Project Directory Layout

```
intellihire-ai/
├── app.py                         # 10-Page Streamlit Web Dashboard
├── database.py                    # SQLite Database Engine (Sessions & Candidates)
├── requirements.txt               # Dependencies
├── README.md                      # Complete Project Documentation & Viva Guide
├── run_app.bat                    # One-Click Windows Application Launcher
├── setup_env.bat                  # One-Click Environment Setup Script
├── test_intellihire.py            # Automated Unit & Integration Tests
├── src/
│   ├── config.py                  # Theme colors, sample JDs, status presets
│   ├── parsers/
│   │   ├── pdf_parser.py          # PyPDF extraction
│   │   ├── docx_parser.py         # Word DOCX extraction (paragraphs & tables)
│   │   └── text_extractor.py      # Unified document validator
│   ├── nlp/
│   │   ├── skills_db.py           # Standard skills dictionary & synonym mappings
│   │   ├── extractor.py           # Name, Email, Degree, Skills, Projects extractor
│   │   └── jd_analyzer.py         # Job description skill parser
│   ├── matching/
│   │   ├── tfidf_matcher.py       # Scikit-Learn TF-IDF Cosine Similarity
│   │   ├── scoring.py             # Composite matching & explainable scoring
│   │   └── multi_job_matcher.py   # Multi-job role benchmark
│   ├── features/
│   │   ├── resume_doctor.py       # Quality audit & suggestions
│   │   ├── interview_generator.py # Template-based interview questions
│   │   └── consistency_checker.py # Anomaly & consistency alerts
│   └── utils/
│       ├── sample_data.py         # Sample resumes generator & loader
│       └── export_helpers.py      # CSV & Report downloads
└── data/
    ├── sample_resumes/            # Fictional PDF, DOCX, and TXT resumes
    └── intellihire.db             # Persistent SQLite database
```

---

## 🚀 Step-by-Step Installation & Execution

### Option 1: One-Click Launch (Windows)
Inside the `intellihire-ai/` folder, simply double-click:
👉 **`run_app.bat`**

### Option 2: Terminal / Command Prompt
```bash
git clone https://github.com/ASChaubey/intellihire-ai.git
cd intellihire-ai
pip install -r requirements.txt
streamlit run app.py
```
Open your browser at: **`http://localhost:8502`** (or `http://localhost:8501`)

---

## 👨‍💻 Author & Developer Credits

- **Developer:** Ashish Chaubey
- **Role:** AI/ML & Python Developer
- **Project Type:** BTech Minor/Major Project • AI Resume Screening & Talent Intelligence System
- **GitHub:** [github.com/ASChaubey](https://github.com/ASChaubey)


---

## ⚡ 1-Click Demo for Viva / Evaluation

1. Open **`http://localhost:8502`**.
2. In the left sidebar, click **"Load 4 Sample Resumes"**.
3. Go to **"3. 🎯 Resume Screening"** and click **"🚀 Analyze & Rank Resumes"**.
4. Explore all 10 pages from the sidebar navigation:
   - **AI Resume Doctor:** Check resume health score out of 100.
   - **Skill Gap Analyzer:** View donut chart of matched vs missing skills.
   - **Blind Screening:** Toggle on to see candidate PII masked.
   - **Project Intelligence:** View extracted projects and tech stacks.
   - **Interview Questions:** See tailored technical and conceptual questions.
   - **Screening History:** View SQLite database history records.
   - **Reports:** Download CSV rankings and TXT reports.

---

## 🎓 BTech Viva & Project Presentation Questions

### Q1: What algorithm is used for resume matching?
> **Answer:** We use a hybrid approach combining **Direct Skill Overlap (60%)** and **TF-IDF (Term Frequency-Inverse Document Frequency) with Cosine Similarity (40%)** using Scikit-Learn. Direct skills check explicit requirements, while TF-IDF captures contextual document relevance.

### Q2: Why did you choose SQLite?
> **Answer:** SQLite is lightweight, serverless, and stores data in a local file (`data/intellihire.db`). It allows persistent tracking of recruiter sessions and candidate review statuses without external database configuration.

### Q3: What is Blind Screening and why is it included?
> **Answer:** Blind screening masks direct personal identifiers (Candidate Name, Email, Contact details) during initial evaluation to eliminate unconscious demographic bias and ensure candidates are evaluated strictly on merit, projects, and skills.

### Q4: Does the AI make final hiring decisions?
> **Answer:** No. IntelliHire AI is strictly a **human-in-the-loop decision-support system**. It triages and scores resumes to assist human recruiters, who retain full authority to change candidate statuses and make final decisions.

---

## 📄 License
MIT License. Created for Educational, Academic, and Professional demonstration.
