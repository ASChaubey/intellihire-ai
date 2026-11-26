"""
Career Advisor & Job Recommendation Engine.
Analyzes a candidate's current programming skills, English proficiency, and experience level
to recommend matching jobs, realistic salary ranges, hiring companies, skill gaps,
and curated YouTube learning roadmaps.
"""
from typing import Any, Dict, List, Tuple


# Career Pathways Database with Real Industry Benchmarks (Indian Tech Market & Global)
CAREER_PROFILES: List[Dict[str, Any]] = [
    {
        "role": "Frontend Web Developer (React / JavaScript)",
        "category": "Web Development",
        "core_skills": ["html", "css", "javascript", "react"],
        "bonus_skills": ["tailwind", "typescript", "next.js", "git", "redux"],
        "min_skills_match": 2,
        "english_importance": "Moderate",
        "salary_range_fresher": "₹3.5 LPA - ₹6.5 LPA",
        "salary_range_experienced": "₹8 LPA - ₹16 LPA (after 2-3 years)",
        "target_companies": [
            "Tech Startups (Swiggy, Zomato, Razorpay, Zepto)",
            "Product Agencies & IT Firms (TCS, Infosys, Wipro, LTI Mindtree, Persistent)",
            "Remote & Boutique Software Agencies (Freelance, Toptal, Upwork)"
        ],
        "learning_roadmap": [
            "1. JavaScript DOM & ES6+ (Async/Await, Fetch API, Closures)",
            "2. React.js Component Lifecycle, Hooks (useState, useEffect, useContext)",
            "3. Tailwind CSS & Responsive Web Design",
            "4. Git & GitHub (creating repositories, branches, Pull Requests)"
        ],
        "youtube_recommendations": [
            {"channel": "Chai aur Code (Hitesh Choudhary)", "topic": "Complete Modern JavaScript & React in Hindi", "search_query": "Chai aur Code React JS playlist"},
            {"channel": "CodeWithHarry", "topic": "Sigma Web Development Course (HTML, CSS, JS, React)", "search_query": "CodeWithHarry Sigma Web Development"},
            {"channel": "Sheryians Coding School", "topic": "Frontend Projects & Modern UI Animations", "search_query": "Sheryians Coding School React playlist"},
            {"channel": "freeCodeCamp.org", "topic": "Full React 18 / 19 Crash Course (English)", "search_query": "freeCodeCamp React course"}
        ]
    },
    {
        "role": "Python Backend / API Developer",
        "category": "Backend Engineering",
        "core_skills": ["python", "sql"],
        "bonus_skills": ["django", "fastapi", "flask", "postgresql", "docker", "git", "rest api"],
        "min_skills_match": 1,
        "english_importance": "Basic to Moderate",
        "salary_range_fresher": "₹4.0 LPA - ₹7.0 LPA",
        "salary_range_experienced": "₹9 LPA - ₹18 LPA (after 2-3 years)",
        "target_companies": [
            "Fintech & Product Companies (Paytm, PhonePe, CRED, Groww)",
            "Enterprise Service Giants (Cognizant, Capgemini, Accenture, HCL)",
            "AI & Data-driven Startups"
        ],
        "learning_roadmap": [
            "1. Core Python (OOPs, Decorators, Generators, File Handling)",
            "2. SQL Queries (Joins, Indexing, Normalization, PostgreSQL/MySQL)",
            "3. FastAPI or Django REST Framework (Building CRUD APIs & Authentication)",
            "4. Basic Git & Postman API Testing"
        ],
        "youtube_recommendations": [
            {"channel": "CodeWithHarry", "topic": "Python for Beginners to Advanced in Hindi", "search_query": "CodeWithHarry Python playlist"},
            {"channel": "Chai aur Code", "topic": "Python full series with Projects", "search_query": "Chai aur Code Python playlist"},
            {"channel": "Tech With Tim", "topic": "FastAPI & Python Backend Development", "search_query": "Tech With Tim FastAPI Python"},
            {"channel": "Amigoscode", "topic": "SQL & PostgreSQL Masterclass", "search_query": "Amigoscode PostgreSQL tutorial"}
        ]
    },
    {
        "role": "Full Stack Developer (MERN / Python-React)",
        "category": "Full Stack",
        "core_skills": ["javascript", "react", "node.js"],
        "bonus_skills": ["mongodb", "express", "typescript", "docker", "postgresql", "tailwind"],
        "min_skills_match": 2,
        "english_importance": "Moderate",
        "salary_range_fresher": "₹4.5 LPA - ₹8.0 LPA",
        "salary_range_experienced": "₹12 LPA - ₹24 LPA (after 2-4 years)",
        "target_companies": [
            "Fast-growing Unicorns (Meesho, Zerodha, Urban Company, Postman)",
            "Global IT Consultancies (Deloitte, EY, PwC Tech, Wipro, Infosys)",
            "US / Europe Remote Startups (via Wellfound / AngelList)"
        ],
        "learning_roadmap": [
            "1. Frontend: React.js + Tailwind + State Management",
            "2. Backend: Node.js & Express.js or Python FastAPI",
            "3. Database: MongoDB (Mongoose) or PostgreSQL (Prisma ORM)",
            "4. Deployment: Render, Vercel, or AWS EC2 with Docker"
        ],
        "youtube_recommendations": [
            {"channel": "Hitesh Choudhary (Chai aur Code)", "topic": "MERN Stack Complete Backend + Frontend Series", "search_query": "Chai aur Code Chai aur Backend Nodejs"},
            {"channel": "Thapa Technical", "topic": "Complete MERN Stack Project in Hindi", "search_query": "Thapa Technical MERN stack course"},
            {"channel": "Dave Gray", "topic": "Full Stack MERN Tutorials (English)", "search_query": "Dave Gray MERN stack"}
        ]
    },
    {
        "role": "Data Analyst / Junior Business Analyst",
        "category": "Data & Analytics",
        "core_skills": ["python", "sql"],
        "bonus_skills": ["pandas", "excel", "tableau", "power bi", "numpy", "statistics"],
        "min_skills_match": 1,
        "english_importance": "Moderate to High",
        "salary_range_fresher": "₹3.5 LPA - ₹6.0 LPA",
        "salary_range_experienced": "₹7 LPA - ₹14 LPA (after 2-3 years)",
        "target_companies": [
            "Analytics Consulting (Mu Sigma, Fractal Analytics, Tiger Analytics, LatentView)",
            "Banking & Finance (HDFC, ICICI, Citi, JP Morgan India, American Express)",
            "E-commerce & Retail (Flipkart, Amazon India, Myntra, Reliance Jio)"
        ],
        "learning_roadmap": [
            "1. Advanced Excel (VLOOKUP, XLOOKUP, Pivot Tables, Dashboards)",
            "2. SQL Queries (Aggregations, Window Functions, Subqueries)",
            "3. Python for Data Analysis (Pandas, NumPy, Data Cleaning)",
            "4. Business Visualization (Power BI or Tableau dashboards)"
        ],
        "youtube_recommendations": [
            {"channel": "Chandoo", "topic": "Excel & Power BI for Beginners to Pro", "search_query": "Chandoo Excel Power BI"},
            {"channel": "Alex The Analyst", "topic": "Complete Data Analyst Bootcamp (SQL, Tableau, Python)", "search_query": "Alex The Analyst Portfolio Project"},
            {"channel": "Krish Naik", "topic": "Data Analytics & Python in Hindi/English", "search_query": "Krish Naik Data Analyst Roadmap"},
            {"channel": "CampusX", "topic": "Python for Data Science & Pandas Hindi", "search_query": "CampusX Pandas playlist"}
        ]
    },
    {
        "role": "AI / Machine Learning Engineer (Junior / Entry-Level)",
        "category": "Artificial Intelligence",
        "core_skills": ["python", "machine learning"],
        "bonus_skills": ["scikit-learn", "pytorch", "tensorflow", "nlp", "llm", "pandas", "deep learning", "langchain"],
        "min_skills_match": 2,
        "english_importance": "High",
        "salary_range_fresher": "₹5.5 LPA - ₹10 LPA",
        "salary_range_experienced": "₹15 LPA - ₹30+ LPA",
        "target_companies": [
            "AI Labs & R&D Units (Microsoft India, Google, Amazon, Adobe, Samsung R&D)",
            "Generative AI Startups & LLM Consultancies",
            "Analytics & IT Services AI divisions (TCS Research, Wipro AI, Infosys AI)"
        ],
        "learning_roadmap": [
            "1. Python & Linear Algebra / Statistics fundamentals",
            "2. Scikit-learn Supervised & Unsupervised Machine Learning",
            "3. Deep Learning & Neural Networks (PyTorch or TensorFlow)",
            "4. GenAI, LLMs, and RAG architectures (LangChain, HuggingFace)"
        ],
        "youtube_recommendations": [
            {"channel": "Krish Naik", "topic": "Complete Machine Learning & Generative AI in Hindi", "search_query": "Krish Naik Machine Learning playlist"},
            {"channel": "CampusX", "topic": "100 Days of Machine Learning in Hindi", "search_query": "CampusX 100 days of ML"},
            {"channel": "StatQuest with Josh Starmer", "topic": "Intuitive Visual ML Algorithms", "search_query": "StatQuest Machine Learning"},
            {"channel": "Andrej Karpathy", "topic": "Neural Networks: Zero to Hero (Best in the world)", "search_query": "Andrej Karpathy Zero to Hero"}
        ]
    },
    {
        "role": "QA Automation / Software Test Engineer",
        "category": "Quality Assurance",
        "core_skills": ["python", "java", "javascript"],
        "bonus_skills": ["selenium", "pytest", "unit testing", "postman", "git", "sql", "jira"],
        "min_skills_match": 1,
        "english_importance": "Moderate",
        "salary_range_fresher": "₹3.2 LPA - ₹5.5 LPA",
        "salary_range_experienced": "₹7 LPA - ₹13 LPA (after 2-3 years)",
        "target_companies": [
            "Major IT Services (TCS, Wipro, Infosys, Tech Mahindra, Mindtree)",
            "Product Companies with testing teams (Oracle, SAP, Cisco)",
            "Fintech & Healthcare software companies"
        ],
        "learning_roadmap": [
            "1. Manual Testing basics (Bug life cycle, Test cases writing, JIRA)",
            "2. Python or Java programming basics",
            "3. Selenium WebDriver or Playwright for browser automation",
            "4. API Testing using Postman"
        ],
        "youtube_recommendations": [
            {"channel": "Mukesh Otwani", "topic": "Automation Testing with Python & Selenium", "search_query": "Mukesh Otwani Selenium Python"},
            {"channel": "SDET - QA Automation Techie", "topic": "Complete Manual & Automation QA in Hindi/English", "search_query": "SDET Automation Testing Selenium"},
            {"channel": "Naveen AutomationLabs", "topic": "Selenium & Playwright Automation", "search_query": "Naveen AutomationLabs Selenium"}
        ]
    },
    {
        "role": "Junior DevOps / Cloud Support Associate",
        "category": "Cloud & Infrastructure",
        "core_skills": ["linux"],
        "bonus_skills": ["bash", "docker", "aws", "git", "ci/cd", "python", "kubernetes"],
        "min_skills_match": 1,
        "english_importance": "Moderate",
        "salary_range_fresher": "₹3.8 LPA - ₹6.5 LPA",
        "salary_range_experienced": "₹9 LPA - ₹18 LPA",
        "target_companies": [
            "Cloud Service Providers & Partners (AWS partners, Cloudreach, Rackspace)",
            "Enterprise IT infrastructure teams (Wipro, Infosys, IBM, HCL)",
            "Mid-sized Tech Startups needing DevOps maintainers"
        ],
        "learning_roadmap": [
            "1. Linux Command Line & Shell/Bash Scripting",
            "2. Networking basics (IP, DNS, Ports, SSH, SSL)",
            "3. Docker Containers (Building images, Dockerfile, Containerizing apps)",
            "4. AWS Fundamentals (EC2, S3, IAM, VPC)"
        ],
        "youtube_recommendations": [
            {"channel": "TrainWithShubham", "topic": "DevOps Zero to Hero in Hindi (Linux, Docker, AWS)", "search_query": "TrainWithShubham DevOps Zero to Hero"},
            {"channel": "Abhishek.Veeramalla", "topic": "Complete DevOps Course with Real Time Projects in Hindi", "search_query": "Abhishek Veeramalla DevOps course"},
            {"channel": "TechWorld with Nana", "topic": "DevOps Beginner Crash Courses (English)", "search_query": "TechWorld with Nana Docker Kubernetes"}
        ]
    }
]


def recommend_careers(
    candidate_skills: List[str],
    english_level: str = "Moderate",
    experience_level: str = "Fresher / College Student"
) -> List[Dict[str, Any]]:
    """
    Evaluates candidate's skill set and English level, matching them to eligible roles,
    salaries, companies, missing skills, and learning roadmaps.
    """
    user_skills_clean = set(s.lower().strip() for s in candidate_skills)
    recommendations = []

    for prof in CAREER_PROFILES:
        core = set(prof["core_skills"])
        bonus = set(prof["bonus_skills"])
        all_role_skills = core.union(bonus)

        matched_core = user_skills_clean.intersection(core)
        matched_bonus = user_skills_clean.intersection(bonus)
        matched_all = matched_core.union(matched_bonus)
        missing_core = core - user_skills_clean
        missing_bonus = bonus - user_skills_clean

        # Calculate readiness percentage
        core_pct = (len(matched_core) / len(core)) * 100.0 if core else 100.0
        bonus_pct = (len(matched_bonus) / max(1, len(bonus))) * 100.0
        readiness_score = round(0.65 * core_pct + 0.35 * bonus_pct, 1)

        # English Impact Note
        english_warning = None
        if prof["english_importance"] == "High" and english_level in ["Basic / Thodi bahut", "No English / Hindi Only"]:
            english_warning = "⚠️ Is role mein communication & English zaroori hai. Technical skills ke sath daily 20 min Spoken English practice karein!"
        elif prof["english_importance"] == "Moderate" and english_level == "No English / Hindi Only":
            english_warning = "ℹ️ Indian service companies aur domestic startups mein job mil sakti hai, par interview clear karne ke liye basic English aani chahiye."

        if len(matched_all) > 0 or len(user_skills_clean) == 0:
            recommendations.append({
                "role": prof["role"],
                "category": prof["category"],
                "readiness_score": readiness_score,
                "matched_skills": sorted(list(matched_all)),
                "missing_core_skills": sorted(list(missing_core)),
                "missing_bonus_skills": sorted(list(missing_bonus)),
                "salary_fresher": prof["salary_range_fresher"],
                "salary_experienced": prof["salary_range_experienced"],
                "target_companies": prof["target_companies"],
                "learning_roadmap": prof["learning_roadmap"],
                "youtube_recommendations": prof["youtube_recommendations"],
                "english_importance": prof["english_importance"],
                "english_warning": english_warning,
            })

    recommendations.sort(key=lambda x: x["readiness_score"], reverse=True)
    return recommendations
