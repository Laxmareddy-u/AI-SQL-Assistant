# AI SQL Assistant

**Live demo:** https://ai-sql-assistant-yg3g.onrender.com

A Flask web app that turns plain-English questions into SQL using the Google Gemini API,
validates the SQL for safety, runs it on a read-only SQLite database and shows the results.

## Tech stack
Python, Flask, Google Gemini API, SQLite, HTML/CSS/Bootstrap 5, Gunicorn (deployment).

## How it works
1. User asks a question -> **question validator** blocks write operations.
2. **Gemini** converts the question to a SQLite `SELECT` query (schema is given in the prompt).
3. **SQL validator** allows only a single `SELECT` statement (no comments, no forbidden keywords).
4. Query runs on SQLite through a **read-only connection** (`mode=ro`).
5. Results are shown in a table, and Gemini writes a short explanation.

## Run locally
```bash
python -m venv venv
venv\Scripts\activate          # Windows   (Linux/macOS: source venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env         # Linux/macOS: cp .env.example .env  -> then add your GEMINI_API_KEY
python database/create_db.py
python database/seed_db.py
python app.py                  # open http://127.0.0.1:5000
```
Get a free API key at https://aistudio.google.com/apikey

## Tests
```bash
pip install pytest
pytest
```

## Project structure
```
app.py                    Flask routes
database/                 create_db.py, seed_db.py (100 customers, 50 products, 1000 orders)
utils/                    gemini_service, prompts, question_validator, sql_validator, db_service
templates/index.html      Bootstrap UI
static/style.css
tests/test_validators.py
```

## Future improvements
Query history, CSV export, charts, authentication, PostgreSQL support.


## Acknowledgement
Inspired by [Naveen21naidu/AI-SQL-Assistant](https://github.com/Naveen21naidu/AI-SQL-Assistant). This version was rebuilt independently to learn Flask and the Gemini API.
