"""
Sample Fictional Resumes Generator and Loader.
Generates realistic fictional resumes in PDF, DOCX, and TXT format for instant demo.
"""
import os
import docx
from reportlab.lib.pagesizes import letter
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

SAMPLE_RESUMES_DATA = [
    {
        "filename": "Aarav_Sharma_Python_Dev",
        "text": """AARAV SHARMA
Bangalore, India | aarav.sharma.dev@fictional.com | +91 98765 43210 | github.com/aarav-dev

PROFESSIONAL SUMMARY
Passionate Python Developer with 2 years of experience building scalable backend microservices, REST APIs, and database solutions using Python, FastAPI, Django, and PostgreSQL.

EDUCATION
B.Tech in Computer Science and Engineering
VTU Bangalore, 2022

TECHNICAL SKILLS
Python, Django, FastAPI, REST API, SQL, PostgreSQL, Docker, Git, Unit Testing, PyTest, Linux, Redis

WORK EXPERIENCE
Junior Python Developer | Apex Cloud Systems, Bangalore
July 2022 - Present
- Built and maintained RESTful backend APIs using FastAPI and PostgreSQL, serving over 100,000 requests daily.
- Implemented automated test suites using PyTest, achieving 85% code coverage.
- Containerized local development environments using Docker and automated CI/CD with Git.

PROJECTS
- Inventory Management API: High-performance microservice developed with Python FastAPI and PostgreSQL.
- Task Scheduler Service: Asynchronous background worker implemented using Python and Redis queue.
"""
    },
    {
        "filename": "Sneha_Patel_Data_Analyst",
        "text": """SNEHA PATEL
Mumbai, India | sneha.patel.data@fictional.com | +91 91234 56789 | linkedin.com/in/snehapatel-mock

PROFESSIONAL SUMMARY
Detail-oriented Data Analyst with 1.5 years of experience transforming raw business metrics into actionable insights using Python Pandas, SQL, Excel, and Power BI.

EDUCATION
B.Sc. in Statistics & Data Science
Mumbai University, 2023

TECHNICAL SKILLS
Python, SQL, Pandas, NumPy, Excel, Power BI, Tableau, Data Analysis, Data Visualization, Statistics, Git

WORK EXPERIENCE
Data Analyst Associate | Insight Global Analytics, Mumbai
August 2023 - Present
- Analyzed regional retail transaction data using SQL queries and Python Pandas.
- Built interactive executive sales dashboards in Power BI used weekly by regional managers.
- Cleaned and prepared large datasets containing over 500,000 customer records.

PROJECTS
- E-Commerce Customer Retention Dashboard: Interactive Power BI dashboard analyzing customer churn patterns.
- Retail Sales Trend Predictor: Data cleaning and exploratory analysis pipeline built in Python Pandas.
"""
    },
    {
        "filename": "Rohan_Verma_ML_Engineer",
        "text": """ROHAN VERMA
Hyderabad, India | rohan.verma.ai@fictional.com | +91 99887 76655 | github.com/rohan-ml

PROFESSIONAL SUMMARY
Machine Learning Engineer with 2.5 years of experience researching, implementing, and deploying predictive ML models and NLP classification pipelines using Scikit-Learn, PyTorch, and Python.

EDUCATION
M.Tech in Artificial Intelligence & Computer Science
IIIT Hyderabad, 2022

TECHNICAL SKILLS
Python, Machine Learning, Scikit-Learn, PyTorch, Pandas, NumPy, NLP, Deep Learning, SQL, Docker, Git, FastAPI

WORK EXPERIENCE
Machine Learning Engineer | NeuroTech Solutions, Hyderabad
September 2022 - Present
- Developed natural language processing (NLP) document classification models with Scikit-Learn and PyTorch.
- Conducted feature engineering and cross-validation, improving model accuracy by 14%.
- Containerized model inference microservices with Docker and deployed them via FastAPI endpoints.

PROJECTS
- Customer Review Sentiment Analyzer: End-to-end NLP text classification pipeline built with Python and Scikit-Learn.
- Predictive Churn System: Supervised machine learning model achieving 89% F1-score on customer datasets.
"""
    },
    {
        "filename": "Pooja_Nair_Web_Developer",
        "text": """POOJA NAIR
Pune, India | pooja.nair.web@fictional.com | +91 94567 12345 | github.com/pooja-webdev

PROFESSIONAL SUMMARY
Creative Full Stack Web Developer with 2 years of experience developing responsive user interfaces and backend applications using HTML5, CSS3, JavaScript, React, Node.js, and MongoDB.

EDUCATION
B.E. in Information Technology
Pune University, 2022

TECHNICAL SKILLS
HTML, CSS, JavaScript, React, Node.js, Express, MongoDB, Git, Tailwind CSS, REST API, Postman

WORK EXPERIENCE
Frontend & Web Developer | PixelCraft Studio, Pune
October 2022 - Present
- Designed and built responsive client web applications using React.js and Tailwind CSS.
- Developed backend REST APIs in Node.js and Express, integrated with MongoDB Atlas.
- Optimized frontend assets, reducing webpage load times by 30%.

PROJECTS
- Collaboration Task Board: Kanban-style web application built with React, Node.js, and MongoDB.
- Portfolio Showcase: Responsive web portal built using HTML5, CSS, and modern JavaScript.
"""
    }
]


def generate_sample_resumes(target_dir: str):
    """Generates TXT, PDF, and DOCX fictional sample resumes."""
    os.makedirs(target_dir, exist_ok=True)
    styles = getSampleStyleSheet()

    for item in SAMPLE_RESUMES_DATA:
        stem = item["filename"]
        txt_path = os.path.join(target_dir, f"{stem}.txt")
        pdf_path = os.path.join(target_dir, f"{stem}.pdf")
        docx_path = os.path.join(target_dir, f"{stem}.docx")

        # 1. Write TXT
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write(item["text"])

        # 2. Write PDF
        try:
            doc = SimpleDocTemplate(pdf_path, pagesize=letter, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
            story = []
            for line in item["text"].split("\n"):
                if line.strip():
                    safe = line.strip().replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                    story.append(Paragraph(safe, styles["Normal"]))
                story.append(Spacer(1, 3))
            doc.build(story)
        except Exception:
            pass

        # 3. Write DOCX
        try:
            d = docx.Document()
            for line in item["text"].split("\n"):
                if line.strip():
                    d.add_paragraph(line.strip())
            d.save(docx_path)
        except Exception:
            pass
