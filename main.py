#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse.

Writes one short line to /output/entry.txt when /output exists and is
writable, otherwise to ./entry.txt. Standard library only, deterministic.
"""

import argparse
import os
import sys

ENTRY = (
    "It works on my machine because my machine is the only witness I've "
    "bribed with 47 undocumented environment variables, a haunted .env, "
    "and dependencies that exist nowhere else on Earth \u2014 the README "
    "isn't documentation, it's a confession."
)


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

    if args.check:
        count = len(ENTRY)
        print(f"characters: {count}")
        print(f"bytes (utf-8): {len(ENTRY.encode('utf-8'))}")
        print(ENTRY)
        if not 1 <= count <= 280:
            print("FAIL: entry must be 1-280 characters", file=sys.stderr)
            return 1
        print("OK: 1-280 characters")
        return 0

    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
