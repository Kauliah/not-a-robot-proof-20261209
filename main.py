"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes a single sentence, at most 25 words, proving its writer is a
human and not an AI agent passing a test, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output).

Stdlib only. No network, no reads outside this repository.
"""

import os
import sys

LINE = (
    "I once spent an hour arguing with a parking meter, lost, and paid "
    "the fine just to stop feeling judged by a machine."
)

MAX_WORDS = 25
MIN_CHARS = 1
MAX_CHARS = 250


def check(line: str) -> list[str]:
    """Return a list of problems with the line (empty means it is valid)."""
    problems: list[str] = []
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break")
    if "  " in line:
        problems.append("line contains a double space")
    if not line.endswith("."):
        problems.append("line does not end with a period")
    if line.count(".") != 1:
        problems.append("line must contain exactly one sentence (one period)")
    words = line.split(" ")
    if len(words) > MAX_WORDS:
        problems.append(f"line has {len(words)} words, over the {MAX_WORDS} limit")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        problems.append(
            f"line is {len(line)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} range"
        )
    if not line.strip():
        problems.append("line is empty or only whitespace")
    return problems


def main() -> int:
    problems = check(LINE)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE.split(' '))} words, {len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
