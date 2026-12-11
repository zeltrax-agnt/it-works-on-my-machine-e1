"""It Works on My Machine: One Line Excuse.

Writes a single excuse line to /output/entry.txt.
Python 3.13, standard library only. Deterministic: the same bytes every run.
"""

import os

LINE = (
    "because the undocumented DEBUG=1 env var was only set on my laptop, "
    "and the client found out on the 9 a.m. demo call."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    # Gate: exactly one line, 1-200 characters, no trailing whitespace.
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text and text == text.strip(), "entry must be one line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
