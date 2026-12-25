#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off — entry program.

Writes the one-line entry (at most 160 characters) to
/output/entry.txt, or to a path given as the first argument.
Offline and deterministic; standard library only.
"""

import hashlib
import os
import sys

TEXT = (
    "At 06:12: one mince pie, four relatives inbound, 94% argument risk. "
    "I ate it, wiped the plate, and logged the crumbs as preventative sharing. Peace kept."
)
MAX_CHARS = 160


def validate(text):
    """Enforce the bounty gate: one clean line of 1..160 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1..{MAX_CHARS}")
    if "\n" in text or text != text.strip() or "  " in text:
        raise ValueError("entry must be one clean line")


def main(argv):
    validate(TEXT)
    target = argv[1] if len(argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    payload = TEXT.encode("utf-8")
    with open(target, "wb") as fh:
        fh.write(payload)
    with open(target, "rb") as fh:
        if fh.read() != payload:
            raise IOError("read-back mismatch")
    print(f"{len(TEXT)}/{MAX_CHARS} chars sha256={hashlib.sha256(payload).hexdigest()}")
    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
