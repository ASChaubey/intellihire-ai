"""
System Configuration, Themes, Sample Job Descriptions & Presets.
Modern Blue, White, and Light-Purple Palette.
"""
from typing import Any, Dict, List

APP_NAME = "IntelliHire AI"
APP_SUBTITLE = "Smart Resume Screening & Talent Intelligence System"
APP_VERSION = "1.0.0"

# Color Palette: Modern Blue, White, and Light-Purple
THEME_COLORS = {
    "primary_blue": "#2563EB",       # Royal Blue
    "accent_purple": "#7C3AED",      # Electric Purple
    "light_purple": "#EDE9FE",       # Soft Light Purple background
    "bg_slate": "#F8FAFC",           # Crisp Light Gray/Slate
    "card_white": "#FFFFFF",
    "text_dark": "#0F172A",
    "text_muted": "#64748B",
    "success_green": "#10B981",
    "warning_amber": "#F59E0B",
    "danger_red": "#EF4444",
}

# 6 Standard Sample Job Descriptions (Beginner & College Viva Ready)
SAMPLE_JOB_DESCRIPTIONS: Dict[str, Dict[str, Any]] = {
    "Python Developer": {
        "title": "Python Backend & API Developer",
        "experience": "0 - 2 Years",
        "salary_fresher": "₹4.0 LPA - ₹7.0 LPA (₹35k - ₹58k/mo)",
        "salary_experienced": "₹9.0 LPA - ₹16.0 LPA (after 2-3 years)",
        "target_companies": "Paytm, PhonePe, Zomato, Swiggy, TCS, Infosys, Cognizant, Product Startups",
        "description": """Job Title: Python Developer
Location: Bangalore / Remote
Experience: 0-2 years

Job Summary:
We are looking for a Python Developer to join our backend engineering team. You will write clean, scalable code using Python, build RESTful APIs with FastAPI or Django, work with relational databases, and write unit tests.

Key Responsibilities:
- Develop robust backend APIs using Python and Django / FastAPI.
- Write efficient SQL queries for PostgreSQL and MySQL databases.
- Integrate third-party web services and REST APIs.
- Write automated unit tests using pytest or unittest.
- Collaborate with frontend teams and version control using Git.

Required Skills:
Python, Django, FastAPI, REST API, SQL, PostgreSQL, Git, Unit Testing, Docker, Linux.

Good to Have:
Redis, Celery, AWS, Basic JavaScript.""",
    },
    "Data Analyst": {
        "title": "Business Data & BI Analyst",
        "experience": "0 - 2 Years",
        "salary_fresher": "₹3.5 LPA - ₹6.5 LPA (₹30k - ₹52k/mo)",
        "salary_experienced": "₹8.0 LPA - ₹14.0 LPA (after 2-3 years)",
        "target_companies": "Fractal, Mu Sigma, HDFC, ICICI, Flipkart, Amazon India, Tiger Analytics",
        "description": """Job Title: Data Analyst
Location: Mumbai / Hybrid
Experience: 0-2 years (Freshers with strong portfolio welcome)

Job Summary:
Seeking an analytical Data Analyst to inspect, cleanse, transform, and model data to discover actionable business insights. You will prepare executive dashboards and write data manipulation scripts.

Key Responsibilities:
- Extract, clean, and analyze datasets using Python Pandas, NumPy, and SQL.
- Build interactive business intelligence dashboards using Power BI or Tableau.
- Perform statistical analysis and identify trends in customer data.
- Automate spreadsheet reports using Advanced Excel (VLOOKUP, Pivot Tables).

Required Skills:
Python, Pandas, NumPy, SQL, Excel, Power BI, Tableau, Data Analysis, Statistics, Data Visualization.

Good to Have:
Matplotlib, Seaborn, Basic Machine Learning, Communication Skills.""",
    },
    "Machine Learning Engineer": {
        "title": "Junior Machine Learning & AI Engineer",
        "experience": "1 - 3 Years",
        "salary_fresher": "₹5.5 LPA - ₹10.0 LPA (₹45k - ₹80k/mo)",
        "salary_experienced": "₹14.0 LPA - ₹25.0 LPA (after 2-3 years)",
        "target_companies": "Microsoft India, Google, Adobe, Samsung R&D, AI Startups, TCS Research",
        "description": """Job Title: Machine Learning Engineer
Location: Hyderabad / Remote
Experience: 1-3 years

Job Summary:
Looking for an ML Engineer to build, evaluate, and deploy predictive models and NLP algorithms into production systems.

Key Responsibilities:
- Design machine learning pipelines using Scikit-Learn, PyTorch, and Pandas.
- Implement natural language processing (NLP) and text classification models.
- Perform feature engineering, hyperparameter tuning, and cross-validation.
- Containerize ML inference models using Docker and deploy as microservices.

Required Skills:
Python, Machine Learning, Scikit-Learn, PyTorch, Pandas, NumPy, NLP, Deep Learning, SQL, Docker, Git.

Good to Have:
TensorFlow, Hugging Face, Transformers, MLOps, FastAPI.""",
    },
    "Web Developer": {
        "title": "Full Stack / Frontend Web Developer (React / Node)",
        "experience": "0 - 2 Years",
        "salary_fresher": "₹3.8 LPA - ₹7.0 LPA (₹32k - ₹58k/mo)",
        "salary_experienced": "₹9.0 LPA - ₹18.0 LPA (after 2-3 years)",
        "target_companies": "Swiggy, Meesho, Razorpay, Zepto, Persistent, Wipro, Remote Tech Agencies",
        "description": """Job Title: Web Developer
Location: Pune / Remote
Experience: 0-2 years

Job Summary:
We are hiring a Web Developer to build modern, responsive web user interfaces and backend server APIs.

Key Responsibilities:
- Build reusable UI components using HTML5, CSS3, JavaScript, and React.js.
- Develop server-side applications and endpoints using Node.js and Express.js.
- Work with MongoDB and MySQL databases for persistent application data.
- Ensure cross-browser compatibility and responsive mobile design with Tailwind CSS.

Required Skills:
HTML, CSS, JavaScript, React, Node.js, Express, MongoDB, Git, Tailwind CSS, REST API.

Good to Have:
TypeScript, Next.js, Redux, Bootstrap.""",
    },
    "DevOps & Cloud Engineer": {
        "title": "Junior Cloud & DevOps Engineer",
        "experience": "0 - 2 Years",
        "salary_fresher": "₹4.5 LPA - ₹8.0 LPA (₹38k - ₹65k/mo)",
        "salary_experienced": "₹11.0 LPA - ₹22.0 LPA (after 2-3 years)",
        "target_companies": "AWS Partners, Infosys, HCL, Red Hat, Cloud Startups, SRE Teams",
        "description": """Job Title: DevOps Engineer
Location: Remote / Bangalore
Experience: 0-2 years

Job Summary:
Looking for an entry-level Cloud & DevOps Engineer to manage containerized applications and automate deployments.

Key Responsibilities:
- Deploy and manage applications in Docker containers.
- Work with Linux command line and Shell/Bash scripting.
- Automate build and deployment pipelines using Git and CI/CD.
- Manage cloud services on AWS (EC2, S3, IAM).

Required Skills:
Linux, Bash, Docker, AWS, Git, CI/CD, Python, Kubernetes.

Good to Have:
Terraform, Prometheus, Grafana.""",
    },
    "QA / Automation Tester": {
        "title": "Software Test & QA Automation Engineer",
        "experience": "0 - 2 Years",
        "salary_fresher": "₹3.2 LPA - ₹5.5 LPA (₹28k - ₹45k/mo)",
        "salary_experienced": "₹7.5 LPA - ₹13.0 LPA (after 2-3 years)",
        "target_companies": "TCS, Wipro, Cognizant, Tech Mahindra, Capgemini, Fintech Firms",
        "description": """Job Title: QA Automation Tester
Location: Noida / Hybrid
Experience: 0-2 years

Job Summary:
We are seeking a QA Tester to write test cases, perform manual testing, and automate API/UI tests.

Key Responsibilities:
- Design and execute test cases for web and mobile software.
- Automate browser test suites using Selenium with Python or Java.
- Perform API testing using Postman.
- Track bugs and coordinate fixes with developers in Jira.

Required Skills:
Unit Testing, Selenium, Python, Java, SQL, Postman, Git, Agile.

Good to Have:
PyTest, JIRA, Playwright.""",
    },
}

# Screening Status Options
SCREENING_STATUSES = [
    "Shortlisted",
    "Under Review",
    "Interview Scheduled",
    "Rejected",
    "Hold",
]
