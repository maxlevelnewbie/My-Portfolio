# Kunal Bawane — Personal Portfolio

A responsive personal portfolio built with **Python Flask**, Jinja, HTML, CSS and vanilla JavaScript.

Design polish follows [Unslop by Damir Sokolovsky](https://heydamir.design/unslop), licensed under CC BY 4.0.

## 1. Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment:

   **Windows**
   ```bash
   py -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies and start Flask:

   ```bash
   pip install -r requirements.txt
   python app.py
   ```

5. Visit http://127.0.0.1:5000

## 2. Personalize before submission

Open `app.py` and update:
- `PROFILE`: your introduction, location and education details.
- `PROJECTS`: the portfolio itself is featured. Add other projects you actually built, with their links when available.
- `EDUCATION`: add school/college dates, expected graduation and relevant coursework.
- `ACHIEVEMENTS`: replace the sample line with genuine achievements or remove the section.

Add your CV as `static/files/resume.pdf`. The resume link appears automatically when the file exists.

## Development tests

```bash
pip install -r requirements-dev.txt
python -m pytest
```

## 3. Deploy online (Render)

1. Create a GitHub repository and push this project.
2. Sign in to Render and choose **New → Web Service**.
3. Connect your GitHub repository.
4. Set:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`
5. Choose the free/available instance option shown in your Render account and deploy.
6. Open the generated `https://...onrender.com` URL and test every link.

The `Procfile` is also included for platforms that use it.

## 4. Important checks

- Replace all sample project and achievement text.
- Upload your own resume PDF.
- Check your email, GitHub and LinkedIn links.
- Test the hosted website on a phone and a laptop.
- Do not publish private contact information you do not want public.

## 5. Viva preparation

Be ready to explain:
- `Flask(__name__)`: creates the Flask application.
- `@app.route("/")`: maps the home URL to the `home()` function.
- `render_template()`: renders the Jinja HTML template and passes Python data into it.
- `static/`: stores CSS, JavaScript and downloadable files.
- `requirements.txt`: lists Python packages needed for deployment.
- Gunicorn: production WSGI server used to run the Flask app.
