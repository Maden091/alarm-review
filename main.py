"""One-line alarm clock product review entry for make.fun."""

import os
import re
from pathlib import Path

REVIEW_LINE = (
    "One star: it rattled across the nightstand until Fitbit applauded the morning jog."
)

URL_PATTERN = re.compile(r"(?:https?://|://|\bwww\.)", re.IGNORECASE)


def validate_review(text: str) -> str:
    """Validate formatting, length, and word-count constraints."""
    if not text:
        raise ValueError("Review must not be empty.")
    if text != text.strip():
        raise ValueError("Review must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("Review must be a single line without tabs.")
    if "  " in text:
        raise ValueError("Review must not contain repeated spaces.")
    if len(text) > 140:
        raise ValueError(f"Review exceeds 140 characters ({len(text)}).")
    if URL_PATTERN.search(text):
        raise ValueError("Review must not contain a URL.")
    words = text.split()
    if not (12 <= len(words) <= 14):
        raise ValueError(f"Review must be 12-14 words (got {len(words)}).")
    return text


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR if set, otherwise /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(env_dir) if env_dir else Path("/output")


def main() -> None:
    review = validate_review(REVIEW_LINE)
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(review + "\n", encoding="utf-8")
    print(review)


if __name__ == "__main__":
    main()
