# Portfolio project context

This is Kunal Bawane's responsive student portfolio, built with Python Flask, Jinja, HTML, CSS and vanilla JavaScript.

- `app.py` contains the profile, skills, project cards, education, achievements and home route.
- `templates/index.html` renders the single-page portfolio.
- `static/css/style.css` contains the dark responsive design and `static/js/main.js` handles navigation and the footer year.
- `documentation/` contains the academic project write-up. `README.md` covers local setup, personalization and Render deployment.
- Run locally with `python app.py` after installing `requirements.txt`. The deployment command is `gunicorn app:app`.
- The portfolio itself is featured in project cards. Achievements appear when added. The resume link appears when `static/files/resume.pdf` exists.
- The app uses a Flask factory and blueprint. Install `requirements-dev.txt` and run `python -m pytest` for tests.
- Find Skills, Frontend Design, Web Design Guidelines, Flask, Pytest Skill and Unslop are installed in `.agents/skills/`. Use Find Skills when asked to discover additional skills.

Use this summary as initial context and inspect individual files when needed for a change. The details above reflect the initial project snapshot.
