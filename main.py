"""One line to your past self before that trade.

Writes exactly one line to /output/entry.txt: a warning from the
entrant's future self, moments before the one trade they regret most.
Stdlib only, fully deterministic: the same line every run.
"""

import os

LINE = (
    "It's you from Friday: the memecoin you buy tonight is down 90% "
    "by Monday, and you're still holding it in March."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit("entry must be 1-280 characters")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text:
        raise SystemExit("entry must be exactly one line")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    verify_written(path, text)


def verify_written(path, expected):
    """Read the file back and prove it holds exactly the intended line.

    A silent write failure (wrong bytes, truncated line, extra newline)
    would hand the judge a different entry, so the program refuses to
    exit cleanly unless the file on disk matches the line byte for byte.
    """
    with open(path, "r", encoding="utf-8", newline="") as f:
        on_disk = f.read()
    if on_disk != expected + "\n":
        raise SystemExit("entry.txt does not match the intended line")
    if len(expected.encode("utf-8")) > 280:
        raise SystemExit("entry is over the 280-character gate")


if __name__ == "__main__":
    main()
