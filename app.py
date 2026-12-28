from pathlib import Path

from flask import Blueprint, Flask, current_app, render_template

portfolio = Blueprint("portfolio", __name__)

# Edit this information as your education, projects and achievements grow.
PROFILE = {
    "name": "Kunal Narayan Bawane",
    "short_name": "Kunal Bawane",
    "headline": "Computer Science & Engineering Student",
    "location": "Vadodara, Gujarat, India",
    "intro": (
        "I am a second-year B.Tech Computer Science and Engineering student "
        "at Parul University. I enjoy learning how software works and building "
        "projects that turn ideas into useful digital experiences."
    ),
    "email": "kunalnarayanabawane@gmail.com",
    "github": "https://github.com/maxlevelnewbie",
    "linkedin": "https://www.linkedin.com/in/kunal-narayan-bawane/",
    "college": "Parul University",
    "degree": "B.Tech — CSE (AI-ML)",
    "year": "2nd Year",
}

SKILLS = [
    ("Languages", ["Python", "C++", "Java", "JavaScript", "TypeScript", "SQL", "Bash", "HTML5", "CSS3", "React.js", "Tailwind CSS"]),
    ("Tools & concepts", ["Node.js", "Version Control","GitHub","Git", "vs code","Linux"]),
]

SKILL_ICONS = {
    "Python": "devicon/python",
    "C++": "devicon/cplusplus",
    "Java": "devicon/java",
    "JavaScript": "devicon/javascript",
    "TypeScript": "devicon/typescript",
    "SQL": "lucide/database",
    "HTML5": "devicon/html5",
    "CSS3": "devicon/css3",
    "React.js": "devicon/react",
    "Tailwind CSS": "devicon/tailwindcss",
    "Node.js": "devicon/nodejs",
    "Version Control": "lucide/git-branch",
    "HTML": "devicon/html5",
    "CSS": "devicon/css3",
    "React": "devicon/react",
    "Flask": "devicon/flask",
    "Jinja": "devicon/jinja",
    "Next.js": "devicon/nextjs",
    "Fastapi": "devicon/fastapi",
    "FastAPI": "devicon/fastapi",
    "Prisma": "devicon/prisma",
    "PostgreSQL": "devicon/postgresql",
    "GitHub": "devicon/github",
    "Git": "devicon/git",
    "Bash": "devicon/bash",
    "vs code": "devicon/vscode",
    "Linux": "devicon/linux",
    "Copilot": "devicon/copilot",

}

# This project is implemented in this repository.
PROJECTS = [
    {
        "number": "01",
        "name": "My-Portfolio",
        "type": "Web development · Academic project",
        "description": "A responsive portfolio that brings my profile, technical skills, education and contact information together in a Flask application.",
        "stack": ["Python", "Flask", "Jinja", "HTML", "CSS", "JavaScript"],
        "url": None,
    },
    {
        "number": "02",
        "name": "AI-PARAKH ",
        "type": "Hackathon Project · Educational",
        "description": "An AI-powered solution for a hackathon challenge.Intelligent Adaptive Assessment Platform using Item Response Theory & Generative AI. It provides personalized assessments, adaptive difficulty, and real-time feedback for students.",
        "stack": ["Python", "Next.js", "Fastapi", "CSS", "TypeScript", "JavaScript"],
        "url": "https://github.com/maxlevelnewbie/AI-PARAKH",
    },
    {
        "number": "03",
        "name": "Travel-Loop",
        "type": "Hackathon Project · Travel",
        "description": "A personalized, modern travel planning platform for creating, managing, and sharing multi-city itineraries with smart budgeting, activity planning, and packing checklists.",
        "stack": ["React", "Next.js", "Prisma", "Tailwind CSS", "TypeScript", "PostgreSQL"],
        "url": "https://github.com/maxlevelnewbie/Travel-Loop",

    },
    {
        "number": "04",
        "name": "Codefolio",
        "type": "Achievement Record· Coding",
        "description": "Contains my solutions to coding problems from various competitive programming platforms and coding practice websites. I use it to track my problem-solving journey, improve my programming skills, and maintain a collection of solutions across different programming languages.",
        "stack": [],
        "url": "https://github.com/maxlevelnewbie/Codefolio",
    },
]

EDUCATION = [
    {
        "qualification": "B.Tech — CSE (AI-ML)",
        "institution": "Parul University",
        "period": "Currently pursuing · 2nd Year",
        "detail": "Computer science and engineering undergraduate studies.",
    }
]

ACHIEVEMENTS = []

@portfolio.route("/")
def home():
    return render_template(
        "index.html",
        profile=PROFILE,
        skills=SKILLS,
        skill_icons=SKILL_ICONS,
        projects=PROJECTS,
        education=EDUCATION,
        achievements=ACHIEVEMENTS,
        resume_available=(Path(current_app.static_folder) / "files" / "resume.pdf").is_file(),
    )


def create_app():
    application = Flask(__name__)
    application.register_blueprint(portfolio)
    return application


app = create_app()

if __name__ == "__main__":
    # Local development only. For deployment, use the production command in README.md.
    app.run(host="127.0.0.1", port=5000, debug=True)
