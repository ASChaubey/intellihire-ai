"""
Comprehensive Technical Skills Database and Synonym Mapping.
Optimized for reliable, industry-standard ATS matching across software, data, cloud, and AI.
"""
from typing import Dict, List, Set

SKILLS_TAXONOMY: Dict[str, List[str]] = {
    "Programming Languages": [
        "python", "javascript", "typescript", "java", "c", "c++", "c#", "go", "golang",
        "rust", "ruby", "php", "swift", "kotlin", "scala", "r", "dart", "matlab",
        "perl", "shell", "bash", "powershell", "sql", "html", "html5", "css", "css3",
        "sass", "scss", "graphql", "solidity", "lua", "julia", "assembly"
    ],
    "Frontend Development": [
        "react", "react.js", "reactjs", "angular", "angularjs", "vue", "vue.js", "vuejs",
        "next.js", "nextjs", "nuxt.js", "nuxtjs", "svelte", "sveltekit", "remix",
        "tailwind", "tailwind css", "bootstrap", "material ui", "chakra ui", "redux",
        "redux toolkit", "mobx", "zustand", "webpack", "vite", "babel", "rxjs",
        "jquery", "webgl", "three.js", "responsive design", "storybook"
    ],
    "Backend & Frameworks": [
        "django", "flask", "fastapi", "spring", "spring boot", "node.js", "nodejs",
        "express", "express.js", "expressjs", "nestjs", "asp.net", "asp.net core", ".net", ".net core",
        "ruby on rails", "rails", "laravel", "symfony", "gin", "echo", "fiber", "actix",
        "rocket", "rest", "rest api", "restful api", "restful apis", "rest apis", "grpc",
        "graphql", "microservices", "celery", "rabbitmq", "apache kafka", "kafka",
        "websockets", "socket.io", "oauth", "jwt", "system design"
    ],
    "AI / ML & Data Science": [
        "machine learning", "deep learning", "nlp", "natural language processing",
        "computer vision", "artificial intelligence", "scikit-learn", "sklearn",
        "pytorch", "tensorflow", "keras", "pandas", "numpy", "scipy", "matplotlib",
        "seaborn", "plotly", "hugging face", "huggingface", "transformers", "llm",
        "large language models", "llms", "langchain", "llamaindex", "rag",
        "retrieval augmented generation", "prompt engineering", "vector database",
        "chromadb", "pinecone", "weaviate", "faiss", "qdrant", "xgboost", "lightgbm",
        "catboost", "opencv", "nltk", "spacy", "gensim", "bert", "gpt", "fine-tuning",
        "data science", "data analysis", "data mining", "feature engineering",
        "predictive modeling", "statistical analysis", "time series", "mlops", "mlflow",
        "weights & biases", "wandb", "dvc", "tensorboard", "cuda", "onnx",
        "power bi", "tableau", "excel", "advanced excel", "statistics"
    ],
    "Cloud & DevOps": [
        "aws", "amazon web services", "ec2", "s3", "lambda", "rds", "cloudformation",
        "azure", "microsoft azure", "gcp", "google cloud", "google cloud platform",
        "docker", "kubernetes", "k8s", "ci/cd", "continuous integration", "continuous deployment",
        "github actions", "gitlab ci", "jenkins", "terraform", "ansible", "helm",
        "prometheus", "grafana", "elk stack", "elasticsearch", "logstash", "kibana",
        "datadog", "splunk", "linux", "ubuntu", "centos", "nginx", "apache", "serverless",
        "cloudflare", "iac", "infrastructure as code"
    ],
    "Databases & Caching": [
        "postgresql", "postgres", "mysql", "sqlite", "mongodb", "mongo", "redis",
        "cassandra", "dynamodb", "elasticsearch", "firebase", "supabase", "ms sql server",
        "sql server", "oracle", "mariadb", "neo4j", "couchbase", "snowflake",
        "bigquery", "redshift", "clickhouse", "cockroachdb", "memcached"
    ],
    "Engineering Practices & Tools": [
        "git", "github", "gitlab", "bitbucket", "jira", "confluence", "agile", "scrum",
        "kanban", "unit testing", "pytest", "unittest", "jest", "mocha", "cypress",
        "selenium", "postman", "swagger", "openapi", "tdd", "test driven development",
        "code review", "object oriented programming", "oop", "oops", "clean code",
        "design patterns", "solid principles", "refactoring", "distributed systems",
        "data structures", "algorithms", "dsa"
    ],
    "Soft Skills & Management": [
        "leadership", "team leadership", "mentoring", "communication", "problem solving",
        "critical thinking", "collaboration", "cross-functional collaboration",
        "time management", "agile management", "project management", "stakeholder management",
        "adaptability", "client facing", "strategic planning", "public speaking"
    ]
}

# Master flat list of all skills (sorted by length descending for regex matching priority)
_all_skills_set = set()
for category_skills in SKILLS_TAXONOMY.values():
    for s in category_skills:
        _all_skills_set.add(s.lower().strip())

MASTER_SKILLS: List[str] = sorted(list(_all_skills_set), key=lambda x: len(x), reverse=True)

# Canonical synonym mapping
SKILL_ALIASES: Dict[str, str] = {
    # Languages
    "golang": "go",
    "py": "python",
    "js": "javascript",
    "ts": "typescript",
    "c sharp": "c#",
    "csharp": "c#",
    "c plus plus": "c++",
    "cpp": "c++",
    "html5": "html",
    "css3": "css",
    
    # Frameworks
    "reactjs": "react",
    "react.js": "react",
    "vuejs": "vue",
    "vue.js": "vue",
    "angularjs": "angular",
    "nodejs": "node.js",
    "expressjs": "express",
    "express.js": "express",
    "nextjs": "next.js",
    "nuxtjs": "nuxt.js",
    "tailwind css": "tailwind",
    "material-ui": "material ui",
    "mui": "material ui",
    "redux toolkit": "redux",
    "rtk": "redux",
    "restful api": "rest api",
    "restful apis": "rest api",
    "rest apis": "rest api",
    "rest": "rest api",
    "django rest framework": "django",
    "drf": "django",
    "spring framework": "spring",
    ".net core": ".net",
    "asp.net": ".net",
    "asp.net core": ".net",
    
    # AI / ML
    "sklearn": "scikit-learn",
    "natural language processing": "nlp",
    "artificial intelligence": "ai",
    "large language models": "llm",
    "llms": "llm",
    "huggingface": "hugging face",
    "weights and biases": "wandb",
    "weights & biases": "wandb",
    "advanced excel": "excel",
    "ms excel": "excel",
    
    # Cloud & DevOps
    "amazon web services": "aws",
    "google cloud platform": "gcp",
    "google cloud": "gcp",
    "microsoft azure": "azure",
    "k8s": "kubernetes",
    "continuous integration": "ci/cd",
    "continuous deployment": "ci/cd",
    "ci / cd": "ci/cd",
    "github actions": "ci/cd",
    "infrastructure as code": "iac",
    
    # Databases
    "postgres": "postgresql",
    "mongo": "mongodb",
    "ms sql": "sql server",
    "ms sql server": "sql server",
    
    # Testing & Practices
    "oops": "oop",
    "object oriented programming": "oop",
    "dsa": "data structures",
    "algorithms and data structures": "data structures",
    "test driven development": "tdd",
}


def normalize_skill(skill: str) -> str:
    """Returns canonical normalized skill name."""
    s = skill.lower().strip()
    return SKILL_ALIASES.get(s, s)
