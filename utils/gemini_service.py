"""Talks to the Google Gemini API."""
import os
import re

from google import genai

from utils.prompts import EXPLAIN_PROMPT, SQL_PROMPT


class GeminiError(Exception):
    """Raised when the Gemini API fails (missing key, rate limit, etc.)."""


_client_instance = None


def _client():
    global _client_instance
    if _client_instance is None:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise GeminiError("GEMINI_API_KEY is not set. Add it to your .env file.")
        _client_instance = genai.Client(api_key=api_key)
    return _client_instance

def _model():
        return os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def _ask(prompt: str) -> str:
    try:
        response = _client().models.generate_content(model=_model(), contents=prompt)
        return (response.text or "").strip()
    except GeminiError:
        raise
    except Exception as exc:  # network errors, 429 rate limit, bad key...
        msg = str(exc)
        if "429" in msg or "RESOURCE_EXHAUSTED" in msg:
            raise GeminiError("Gemini rate limit reached. Please wait a minute and try again.")
        raise GeminiError(f"Gemini API error: {msg[:200]}")


def clean_sql(text: str) -> str:
    """Remove markdown code fences like ```sql ... ``` from the model output."""
    text = re.sub(r"^```(?:sql)?\s*", "", text.strip(), flags=re.IGNORECASE)
    text = re.sub(r"\s*```$", "", text)
    return text.strip()


def generate_sql(question: str) -> str:
    return clean_sql(_ask(SQL_PROMPT.format(question=question)))


def explain_results(question: str, sql: str, columns, rows) -> str:
    preview = f"Total rows returned: {len(rows)}. First rows:\n" + ("\n".join(str(r) for r in rows[:10]) or "(no rows)")
    prompt = EXPLAIN_PROMPT.format(question=question, sql=sql,
                                   columns=", ".join(columns), rows=preview)
    return _ask(prompt)
