#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse.

Writes one short line to /output/entry.txt when /output exists and is
writable, otherwise to ./entry.txt. Standard library only, deterministic.
"""

import argparse
import os
import sys
import tempfile

ENTRY = (
    "It works on my machine because my machine is the only witness I've "
    "bribed with 47 undocumented environment variables, a haunted .env, "
    "and dependencies that exist nowhere else on Earth \u2014 the README "
    "isn't documentation, it's a confession."
)


def validate(entry: str) -> None:
    """Enforce the bounty gate before anything is written."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(entry)}")
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def output_path() -> str:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the one-line AI excuse to entry.txt."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate the entry (UTF-8, 1-280 characters) and print its count.",
    )
    args = parser.parse_args(argv)

    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    if args.check:
        print(f"characters: {len(ENTRY)}")
        print(f"bytes (utf-8): {len(ENTRY.encode('utf-8'))}")
        print(f"remaining: {280 - len(ENTRY)}")
        print(ENTRY)
        print("OK: single line, UTF-8, 1-280 characters")
        return 0

    path = output_path()
    # Atomic write: a judge never sees a half-written confession.
    directory = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY + "\n")
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
