"""Write one funny performance review line to entry.txt.

The review is a fixed string baked into this file. The program only
decides where the output goes: the MAKEFUN_OUTPUT_DIR environment
variable when set, otherwise /output. It creates the folder if needed
and writes the line exactly, with no trailing newline, so the grader
sees precisely the characters of the review and nothing else.
"""

import os

REVIEW = (
    "Rating: Exceeds Expectations. He delegated his own performance "
    "review to the employee under review — then never read the result."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
