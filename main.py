#!/usr/bin/env python3
"""Write a one-line product review of being human to /output/entry.txt.

Gate (from the competition kit): /output/entry.txt must be UTF-8 text of
1 to 180 characters, not only white space. The judge brief additionally
asks for a single sentence of 25 words or fewer that closes with a star
rating of one to five stars, so this program validates all of that
before writing anything.
"""

import os
import re
import shutil
import sys
import tempfile

ENTRY = (
    "Slept wrong, woke neck-wrecked, bit my own cheek twice at lunch, "
    "forgot why I entered the kitchen, sneezed mid-sentence"
    "—three stars deducted for betrayal: ★★☆☆☆"
)

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 180
MAX_WORDS = 25
RATING_RE = re.compile(r"([★☆]{5})$")


def validate(text):
    """Raise ValueError unless text satisfies the gate and judge brief."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry is not a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, brief allows {MAX_WORDS}")
    match = RATING_RE.search(text)
    if not match:
        raise ValueError("entry does not close with a five-symbol star rating")
    stars = match.group(1).count("★")
    if not 1 <= stars <= 5 or match.group(1) != "★" * stars + "☆" * (5 - stars):
        raise ValueError("closing rating is not one to five filled stars")
    body = text[: match.start()]
    if any(mark in body for mark in ".!?"):
        raise ValueError("entry is more than one sentence")
    return text


def clear_contents(directory):
    """Remove every entry inside directory, never following symlinks.

    The directory itself is kept. A symlinked child is unlinked, not
    emptied through; a real subdirectory is removed whole.
    """
    info = os.lstat(directory)
    if not os.path.isdir(directory) or os.path.islink(directory):
        raise ValueError(f"{directory} is not a real directory")
    del info
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.islink(path) or not os.path.isdir(path):
            os.unlink(path)
        else:
            shutil.rmtree(path)


def main():
    text = validate(ENTRY)
    data = text.encode("utf-8")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clear_contents(OUTPUT_DIR)

    # Atomic write: stage beside the target, fsync, then rename over it.
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(OUTPUT_DIR, OUTPUT_NAME))
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    # Readback verify: the file must hold exactly the entry bytes,
    # with no trailing newline added.
    with open(os.path.join(OUTPUT_DIR, OUTPUT_NAME), "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("readback mismatch: /output/entry.txt differs from entry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
