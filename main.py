"""The One-Sentence Debugging Rule -- make.fun entry.

Writes a single debugging rule (at most 200 characters) to entry.txt
inside the output directory the grader provides
(MAKEFUN_OUTPUT_DIR, /output in the grading sandbox).

Pure Python 3 standard library, no third-party packages, no network,
no files read from outside this repository.
"""

import os
import sys

# The trap this rule names: a silent failure -- a call that reports
# success while doing nothing. The move: verify the effect the call
# was supposed to have, not the code it returned.
RULE = (
    "If a call returns success but nothing changed, the success is the bug: "
    "assert the side effect, not the status code, before trusting it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = RULE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit("rule must be 1 to 200 characters, got %d" % len(text))
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
