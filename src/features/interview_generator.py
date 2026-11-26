"""
Local Template-Based Interview Question Generator.
Generates Technical, Conceptual, and Project-based questions based on JD, candidate skills,
and extracted projects without requiring paid APIs.
"""
from typing import Any, Dict, List


# Template Question Bank categorized by skill
QUESTION_TEMPLATES: Dict[str, Dict[str, List[str]]] = {
    "python": {
        "conceptual": [
            "What is the difference between Python lists and tuples, and when would you use each?",
            "Explain Python's GIL (Global Interpreter Lock) and how it affects multithreading.",
            "How do Python generators work, and what are the memory benefits of using the 'yield' keyword?"
        ],
        "technical": [
            "How do you handle exceptions properly in Python, and what is the difference between 'except Exception' vs specific exceptions?",
            "Explain the difference between shallow copy and deep copy in Python."
        ]
    },
    "sql": {
        "conceptual": [
            "What is the difference between an INNER JOIN and a LEFT JOIN in SQL?",
            "What are database indexes, and how do they speed up query performance?"
        ],
        "technical": [
            "Write an SQL query to find the second highest salary from an Employee table.",
            "Explain the difference between WHERE and HAVING clauses."
        ]
    },
    "javascript": {
        "conceptual": [
            "Explain the event loop, callback queue, and microtask queue in JavaScript.",
            "What is the difference between 'let', 'const', and 'var'?"
        ],
        "technical": [
            "How does asynchronous execution work with Promises and async/await?",
            "What is closure in JavaScript? Can you give a practical real-world example?"
        ]
    },
    "react": {
        "conceptual": [
            "Explain the concept of the Virtual DOM in React and how reconciliation works.",
            "What are React Hooks? Why were they introduced to replace class lifecycle methods?"
        ],
        "technical": [
            "What is the difference between useEffect with an empty dependency array vs without dependencies?",
            "How do you optimize rendering performance in a large React component tree?"
        ]
    },
    "machine learning": {
        "conceptual": [
            "What is the difference between overfitting and underfitting, and how do you prevent them?",
            "Explain the bias-variance tradeoff in machine learning."
        ],
        "technical": [
            "How do Precision, Recall, and F1-Score differ, and which would you optimize for fraud detection?",
            "Explain how Cross-Validation works and why simple train/test split is sometimes risky."
        ]
    },
    "docker": {
        "conceptual": [
            "What is the difference between a Docker Image and a Docker Container?",
            "How do Docker volumes provide persistent data storage across container restarts?"
        ],
        "technical": [
            "What best practices do you follow to minimize the size of a production Docker image?"
        ]
    },
    "git": {
        "conceptual": [
            "What is the difference between 'git merge' and 'git rebase'?",
            "How do you resolve a Git merge conflict safely?"
        ],
        "technical": [
            "What command would you use to undo the most recent commit without losing your staged changes?"
        ]
    }
}


def generate_interview_questions(
    candidate_profile: Dict[str, Any],
    jd_skills: List[str]
) -> Dict[str, List[str]]:
    """
    Generates tailored interview questions based on candidate skills and projects.
    """
    candidate_skills = set(candidate_profile.get("skills", []))
    projects = candidate_profile.get("projects", [])

    conceptual_qs: List[str] = []
    technical_qs: List[str] = []
    project_qs: List[str] = []

    # 1. Conceptual & Technical Questions based on skills
    for skill, questions in QUESTION_TEMPLATES.items():
        if skill in candidate_skills or skill in jd_skills:
            conceptual_qs.extend(questions.get("conceptual", []))
            technical_qs.extend(questions.get("technical", []))

    # General fallbacks if candidate has niche skills
    if not conceptual_qs:
        conceptual_qs = [
            "Can you walk us through the software development lifecycle (SDLC) methodologies you are most comfortable with?",
            "How do you approach debugging and root-cause analysis when an unexpected bug occurs in production?",
            "How do you design database schemas to avoid redundant data and ensure data integrity?"
        ]
    if not technical_qs:
        technical_qs = [
            "What is your approach to writing modular, testable, and clean code?",
            "How do you manage version control and collaborative branching using Git?"
        ]

    # 2. Project-Based Questions
    if projects:
        for p in projects[:3]:
            p_name = p.get("name", "your key project")
            project_qs.append(f"In your project '{p_name}', what were the most significant technical challenges you faced, and how did you resolve them?")
            project_qs.append(f"What technology choices did you make in '{p_name}', and what would you architect differently if you rebuilt it today?")
    else:
        project_qs = [
            "Describe the most complex coding project you have worked on. What was your specific architectural contribution?",
            "Tell us about a time you had to learn a new tool or technology quickly to complete a project milestone."
        ]

    return {
        "conceptual": conceptual_qs[:4],
        "technical": technical_qs[:4],
        "project": project_qs[:3],
    }
