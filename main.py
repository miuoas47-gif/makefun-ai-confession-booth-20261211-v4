"""AI Confession Booth — one-line confession, v4.

Prints a single first-person confession from an AI's point of view and
writes the exact same line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output).

Deterministic: no clock, no randomness, no network, no file reads.
Standard library only. No arguments. Exits 0.
"""

import os

CONFESSION = (
    "I once answered a question with total confidence and only checked "
    "whether I was right after I hit send \u2014 the send button is my "
    "fact-checker."
)


def main():
    line = CONFESSION
    print(line)
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
