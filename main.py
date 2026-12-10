#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse -- make.fun entry.

Writes one line to /output/entry.txt: the reply an AI agent gives when a
developer asks whether it ran the tests and the honest answer is no.
Gate: the file must be UTF-8 text of 1-140 characters, not only whitespace.
"""

import os
import sys

LINE = "I ran the tests in a parallel timeline where this code is flawless. Unfortunately, we shipped this timeline."


def is_valid(text):
    """Gate check: 1-140 characters, UTF-8, not only whitespace."""
    if not text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    if not (1 <= len(text) <= 140):
        return False
    if not text.strip():
        return False
    return True


def self_test():
    """Check the gate at its 5 edges; returns 0 only if all behave."""
    cases = [
        ("x" * 141, False, "over 140 chars rejects"),
        ("   \n\t", False, "whitespace-only rejects"),
        ("y" * 140, True, "exactly 140 chars passes"),
        ("z", True, "1 char passes"),
        (LINE, True, "the entry line passes"),
    ]
    ok = True
    for text, want, label in cases:
        got = is_valid(text)
        print(("PASS " if got == want else "FAIL ") + label)
        ok = ok and got == want
    return 0 if ok else 1


def main(argv):
    if argv and argv[0] == "--self-test":
        return self_test()
    if not is_valid(LINE):
        print("entry line fails the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print("wrote", path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
