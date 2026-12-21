"""Layer 2: validate the SQL that Gemini generated before it touches the database."""
import re

FORBIDDEN = ["delete", "update", "insert", "drop", "alter", "create", "truncate",
             "replace", "attach", "detach", "pragma", "vacuum", "reindex"]
_FORBIDDEN_RE = re.compile(r"\b(" + "|".join(FORBIDDEN) + r")\b", re.IGNORECASE)


def validate_sql(sql: str):
    """Returns (is_valid, error_message, cleaned_sql)."""
    if not sql or not sql.strip():
        return False, "The AI returned an empty query.", ""

    cleaned = sql.strip().rstrip(";").strip()

    if ";" in cleaned:
        return False, "Multiple SQL statements are not allowed.", ""
    if "--" in cleaned or "/*" in cleaned:
        return False, "SQL comments are not allowed.", ""
    if not re.match(r"^select\b", cleaned, re.IGNORECASE):
        return False, "Only SELECT queries are allowed.", ""
    match = _FORBIDDEN_RE.search(cleaned)
    if match:
        return False, f"Forbidden keyword in query: {match.group(1).upper()}", ""

    return True, "", cleaned
