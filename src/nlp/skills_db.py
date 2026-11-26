"""
Comprehensive Technical Skills Database and Synonym Mapping.
Optimized for reliable, beginner-friendly matching.
"""
from typing import Dict, List, Set

# Master taxonomy of standard software, data, and cloud skills
MASTER_SKILLS: List[str] = [
    # Programming Languages
    "python", "javascript", "typescript", "java", "c", "c++", "c#", "go", "golang",
    "rust", "ruby", "php", "swift", "kotlin", "scala", "r", "dart", "sql", "html", "css",
    "bash", "shell",
    
    # Web & Frameworks
    "react", "react.js", "angular", "vue", "vue.js", "next.js", "node.js", "nodejs",
    "express", "express.js", "django", "flask", "fastapi", "spring", "spring boot",
    "bootstrap", "tailwind", "tailwind css", "redux", "graphql", "rest api", "restful api",
    
    # Data Science & AI/ML
    "machine learning", "deep learning", "nlp", "natural language processing",
    "computer vision", "scikit-learn", "sklearn", "pytorch", "tensorflow", "keras",
    "pandas", "numpy", "scipy", "matplotlib", "seaborn", "data analysis", "data visualization",
    "power bi", "tableau", "excel", "advanced excel", "statistics", "transformers", "llm",
    "langchain",
    
    # Cloud & DevOps
    "aws", "amazon web services", "azure", "gcp", "google cloud", "docker",
    "kubernetes", "k8s", "ci/cd", "git", "github", "gitlab", "linux", "terraform",
    
    # Databases
    "mysql", "postgresql", "postgres", "mongodb", "sqlite", "redis", "firebase",
    
    # Core CS & Tools
    "data structures", "algorithms", "dsa", "object oriented programming", "oops",
    "postman", "jira", "agile", "scrum", "unit testing", "pytest"
]

# Canonical normalization map
SKILL_ALIASES: Dict[str, str] = {
    "react.js": "react",
    "vue.js": "vue",
    "node.js": "node.js",
    "nodejs": "node.js",
    "express.js": "express",
    "sklearn": "scikit-learn",
    "postgres": "postgresql",
    "golang": "go",
    "k8s": "kubernetes",
    "restful api": "rest api",
    "rest apis": "rest api",
    "tailwind css": "tailwind",
    "advanced excel": "excel",
    "natural language processing": "nlp",
    "amazon web services": "aws",
    "google cloud": "gcp",
}


def normalize_skill(skill: str) -> str:
    """Returns canonical normalized skill name."""
    s = skill.lower().strip()
    return SKILL_ALIASES.get(s, s)
