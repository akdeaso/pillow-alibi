"""Entry for 'The Pillow's Alibi: One Funny Line'.

Writes one excuse line, in the pillow's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt,
per the bounty rules). Standard library only.
"""

import os
import sys

ENTRY = (
    "At 6:47 you whispered 'Megan' into my case with your wife "
    "Sarah beside you. I kept your face buried till 7:30 — I'm a "
    "pillow, not a divorce lawyer."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) < MIN_CHARS:
        raise ValueError("entry must be at least %d character" % MIN_CHARS)
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
