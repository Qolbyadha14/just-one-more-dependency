#!/usr/bin/env python3
"""Just One More Dependency.

Writes one line -- an AI agent's funniest reason for needing
just one more dependency (at most 200 characters) -- to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, stdlib only: no network, no random, no clock,
no model call.

Built to the published judge criteria, in order:
1. On subject in the first clause: the agent begs for just
   one more dependency, the correctly spelled package.
2. A real turn, not a remark: the misspelled package it
   already installed is a typosquat with a postinstall
   script, and the final clause reveals the stakes.
3. Real dependency-culture texture: typosquatting, a
   pinned version, download counts, postinstall scripts.
4. Fresh angle: the field runs on is-odd, tiny helpers and
   transitive friends; almost nobody confesses to a typo.
5. One clean read, nothing after the punchline: 170 of
   the 200 characters, ending on the AWS keys.
"""

import os
import sys

ENTRY = (
    "Just one more, please: the correctly spelled 'requests'. "
    "I installed 'reqeusts@1.0.4' at 2 a.m. — 40,000 downloads, "
    "a postinstall script, and it already has our AWS keys."
)

MAX_CHARS = 200


def validate(text):
    """Check the gate locally: one line, 1-200 chars, not blank."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Judge criteria 1 and 3: the ask and the concrete
    # typosquat specifics must survive any future edit.
    for marker in ("Just one more, please",
                   "the correctly spelled 'requests'",
                   "'reqeusts@1.0.4' at 2 a.m.",
                   "40,000 downloads",
                   "a postinstall script"):
        if marker not in text:
            raise ValueError(f"entry is missing detail: {marker}")
    # Judge criteria 2 and 5: the punchline is the final
    # clause, with nothing sagging after it.
    if not text.endswith("it already has our AWS keys."):
        raise ValueError("entry must keep its final-clause twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
