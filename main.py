"""One-Star Reviews of Planet Earth.

Writes a single one-line, 1-star review of Planet Earth to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The review is a fixed, hand-written line: 146 characters, plain UTF-8 text,
one line, no trailing newline issues. Deterministic: the same bytes on
every run. Python standard library only.
"""

import os

ENTRY = (
    "One star. Lovely views, but the Wi-Fi dies the second you step "
    "outside, and customer service hasn't answered a single prayer "
    "in 4.5 billion years."
)


def main() -> None:
    # Gate: the entry must be 1-159 characters of non-blank UTF-8 text.
    if not 1 <= len(ENTRY) <= 159 or not ENTRY.strip():
        raise SystemExit("entry fails the 1-159 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
