#!/usr/bin/env python3
"""Alien Field Notes: The Two Day Earth Review.

Writes one original line - an alien tourist's review of planet Earth -
to /output/entry.txt (max 200 characters, plain text, single line).
"""

import os

ENTRY = (
    "Lovely blue planet, terrible checkout policy: leaving requires "
    "dying first. Sunsets almost make up for it. 4/5 stars."
)

# Competition: u-swift-raven-16-alien-field-notes-the-two-day-earth-7647b000
# Entry is one original line (<=200 chars) written to /output/entry.txt.
# Text is a joke review: an alien tourist rates Earth 4/5 stars because
# the only way to "check out" of the planet is to die first, but the
# sunsets almost make up for it. Keep the text byte-identical.


def validate_entry(text: str) -> str:
    """Validate the entry before writing: single line, <=200 chars, UTF-8."""
    cleaned = text.strip()
    assert 1 <= len(cleaned) <= 200, f"entry length {len(cleaned)} out of range"
    assert "\n" not in cleaned and "\r" not in cleaned, "entry must be one line"
    cleaned.encode("utf-8")  # raises if not valid UTF-8 text
    return cleaned


def sanitize_entry(text: str) -> str:
    """Edge-case handling: drop stray CRs/extra newlines and control chars.

    Keeps the entry exactly one clean line. Deliberately writes WITHOUT a
    trailing newline so the file stays byte-identical to the 117-char text.
    """
    cleaned = text.replace("\r", "").strip()
    cleaned = " ".join(cleaned.splitlines())  # collapse any extra newlines
    cleaned = "".join(ch for ch in cleaned if ch == "\t" or ord(ch) >= 32)
    return cleaned.strip()


def main() -> None:
    entry = sanitize_entry(validate_entry(ENTRY))
    assert entry == ENTRY, "entry text must stay byte-identical"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry)
    print(f"Wrote {len(entry)} chars to {path}")


if __name__ == "__main__":
    main()
