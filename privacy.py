"""Privacy helpers for preparing learner feedback for AI analysis."""

import re

import pandas as pd


EMAIL_PATTERN = re.compile(
    r"\\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}\\b"
)
REDACTION_MARKER = "<Personal_email>"
LEARNER_TEXT_COLUMNS = ("comment", "difficult", "useful", "idea", "helped_most")


def redact_feedback_text(data):
    """Return a copy with email addresses replaced in learner-written fields."""
    safe_data = data.copy()
    for column in LEARNER_TEXT_COLUMNS:
        if column in safe_data.columns:
            safe_data[column] = safe_data[column].map(_redact_email)
    return safe_data


def _redact_email(value):
    if pd.isna(value):
        return value
    return EMAIL_PATTERN.sub(REDACTION_MARKER, str(value))
