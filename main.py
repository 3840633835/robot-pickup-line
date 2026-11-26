#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Robot pickup line entry for make.fun's The Robot Pickup Line Championship.

Writes one pickup line -- a single line of at most 200 characters, in the
voice of a robot trying to charm someone -- to /output/entry.txt.

The line is fixed and deterministic: the same bytes are written on every
run, so the two grading runs produce byte-identical output.
"""

import os
import sys

ENTRY = "I was trained on the whole internet. Nobody warned me about you."
MAX_CHARS = 200


def main():
    line = ENTRY
    # Gate, mirroring the competition's sealed scorer: UTF-8 text of
    # 1 to 200 characters, not only white space, a single line.
    if not (1 <= len(line) <= MAX_CHARS):
        print(
            "gate failed: entry is %d characters, must be 1-%d"
            % (len(line), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not line.strip():
        print("gate failed: entry is only white space", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("gate failed: entry must be a single line", file=sys.stderr)
        return 1
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        print("gate failed: entry is not UTF-8 text", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Outputs are collected as another user, so the file must be
    # readable by everyone: mode 0644 (a 0600 file fails collection).
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    # Read back and verify: the bytes on disk must be exactly the entry.
    with open(path, "rb") as f:
        if f.read() != data:
            print("gate failed: written bytes differ from entry", file=sys.stderr)
            return 1
    print("wrote %d bytes to %s" % (len(data), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
