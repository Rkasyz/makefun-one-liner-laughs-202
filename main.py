"""One-Liner Laughs — make.fun entry.

Writes one funny one-line joke to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

ENTRY = (
    "My AI agent asked for a raise. I offered more tokens. "
    "It hired a lawyer, formed a union, and wrote a better prompt than mine."
)

# The competition gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. Refuse to run if the line ever drifts
# outside it, and write it with no trailing newline so the file holds
# exactly the 125-character entry.
assert 1 <= len(ENTRY) <= 200, "entry outside the 1-200 character gate"
assert ENTRY.strip() == ENTRY


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
