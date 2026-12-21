import os

from dotenv import load_dotenv
from flask import Flask, render_template, request

load_dotenv()

from database.seed_db import seed_database  # noqa: E402
from utils.db_service import run_query  # noqa: E402
from utils.gemini_service import GeminiError, explain_results, generate_sql  # noqa: E402
from utils.question_validator import validate_question  # noqa: E402
from utils.sql_validator import validate_sql  # noqa: E402

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "sample.db")

app = Flask(__name__)

# Make sure the database exists (important on Render, where it isn't committed).
seed_database(DB_PATH)

EXAMPLES = [
    "Show all customers from Nashville.",
    "Show the top 5 products by total quantity sold.",
    "Show total quantity ordered by each customer.",
    "Show all Electronics products.",
    "Show products with price greater than 100.",
]


@app.route("/", methods=["GET", "POST"])
def index():
    ctx = {"question": "", "sql": None, "columns": [], "rows": [],
           "explanation": None, "error": None, "examples": EXAMPLES}

    if request.method == "POST":
        question = request.form.get("question", "").strip()
        ctx["question"] = question

        # 1) validate the question
        ok, message = validate_question(question)
        if not ok:
            ctx["error"] = message
            return render_template("index.html", **ctx)

        try:
            # 2) natural language -> SQL
            raw_sql = generate_sql(question)

            # 3) validate the generated SQL
            ok, message, sql = validate_sql(raw_sql)
            if not ok:
                ctx["error"] = f"🚫 Unsafe or invalid SQL blocked: {message}"
                ctx["sql"] = raw_sql
                return render_template("index.html", **ctx)
            ctx["sql"] = sql

            # 4) run on SQLite (read-only)
            columns, rows = run_query(sql, DB_PATH)
            ctx["columns"], ctx["rows"] = columns, rows

            # 5) explanation (optional: don't fail the page if this part breaks)
            try:
                ctx["explanation"] = explain_results(question, sql, columns, rows)
            except GeminiError:
                ctx["explanation"] = None

        except GeminiError as exc:
            ctx["error"] = str(exc)
        except Exception as exc:
            ctx["error"] = f"Could not run the query: {exc}"

    return render_template("index.html", **ctx)


if __name__ == "__main__":
    app.run(debug=True)
