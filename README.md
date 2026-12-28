<div align="center">
  <img src="static/profile-photo.jpg" width="144" height="144" alt="Kunal Narayan Bawane" />

  <h1>Kunal Bawane | Portfolio</h1>

  <p>Personal portfolio of a Computer Science and Engineering student at Parul University.</p>

  <p>
    <a href="https://github.com/maxlevelnewbie">GitHub</a> ·
    <a href="https://www.linkedin.com/in/kunal-narayan-bawane/">LinkedIn</a>
  </p>
</div>

## Overview

A responsive, single-page portfolio built with Flask and Jinja. It presents my profile, technical skills, selected projects, education and contact links in a blue-and-ivory design.

## Features

- Profile introduction with a portrait
- Technology badges with icons loaded from Iconify
- Project cards with technology stacks and GitHub links
- Education and contact sections
- Responsive navigation for smaller screens
- Keyboard focus styles and a skip link
- Optional resume link when a PDF is available

## Selected projects

| Project | Focus |
| --- | --- |
| My-Portfolio | This Flask-based portfolio |
| [AI-PARAKH](https://github.com/maxlevelnewbie/AI-PARAKH) | Adaptive assessment platform |
| [Travel-Loop](https://github.com/maxlevelnewbie/Travel-Loop) | Multi-city travel planning |
| [Codefolio](https://github.com/maxlevelnewbie/Codefolio) | Competitive programming solutions |

## Technology

| Area | Tools |
| --- | --- |
| Backend | Python, Flask, Jinja |
| Frontend | HTML, CSS, JavaScript |
| Icons | Devicon and Lucide through Iconify |
| Testing | pytest |
| Deployment | Gunicorn, Procfile |

## Project structure

~~~text
app.py                   Flask application and portfolio content
templates/               Page and reusable badge templates
static/css/              Responsive styles
static/js/               Navigation and footer behavior
static/profile-photo.jpg Profile portrait
tests/                   Flask and template tests
documentation/           Academic and technical notes
~~~

## Development reference

| Task | Command |
| --- | --- |
| Install dependencies | `pip install -r requirements.txt` |
| Run locally | `python app.py` |
| Install test dependencies | `pip install -r requirements-dev.txt` |
| Run tests | `python -m pytest` |
| Production server | `gunicorn app:app` |

The local site runs at [127.0.0.1:5000](http://127.0.0.1:5000). Technology icons require internet access to Iconify.

## Design credit

Design polish follows [Unslop by Damir Sokolovsky](https://heydamir.design/unslop), licensed under CC BY 4.0.
