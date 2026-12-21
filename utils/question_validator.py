"""Layer 1: block obviously unsafe questions before they reach Gemini."""
import re

BLOCKED_WORDS = ["delete", "update", "insert", "drop", "alter", "create", "truncate", "replace"]
_PATTERN = re.compile(r"\b(" + "|".join(BLOCKED_WORDS) + r")\b", re.IGNORECASE)


def validate_question(question: str):
    """Returns (is_valid, error_message)."""
    if not question or not question.strip():
        return False, "Please enter a question."
    if len(question) > 500:
        return False, "Question is too long (max 500 characters)."
    if _PATTERN.search(question):
        return False, ("🚫 Data modification operations are not supported. "
                       "Please ask a read-only question.")
    return True, ""
