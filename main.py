"""One Line to Your Younger Self — make.fun entry.

Writes the single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Standard library only.
"""

import os

LINE = (
    "Your mother was right about the shoes \u2014 buy the ones that fit, "
    "and stop limping through years you can't get back."
)


def validate(text):
    """Mirror the bounty gate: UTF-8, 1-200 chars, not only whitespace,
    a single line. Also rejects control characters and padded edges,
    which would waste the one breath the judge gives the line."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(c) < 32 for c in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back and prove the file is byte-for-byte the intended line.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("written entry does not match the intended line")
    validate(written.decode("utf-8"))
    print("verified %s (%d chars)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
