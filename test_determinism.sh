#!/bin/sh
# Determinism + gate check for the robot pickup line entry.
# Runs main.py twice into separate directories and verifies:
#   1. both runs succeed,
#   2. the two outputs are byte-identical,
#   3. the output matches the committed entry.txt byte for byte,
#   4. the output passes the competition gate (UTF-8, 1-200 chars,
#      single line, not only white space),
#   5. the output file is mode 0644 (readable by every user).
set -eu
cd "$(dirname "$0")"

OUT1="$(mktemp -d)"
OUT2="$(mktemp -d)"
trap 'rm -rf "$OUT1" "$OUT2"' EXIT

MAKEFUN_OUTPUT_DIR="$OUT1" python3 main.py
MAKEFUN_OUTPUT_DIR="$OUT2" python3 main.py

cmp -s "$OUT1/entry.txt" "$OUT2/entry.txt" \
  || { echo "FAIL: two runs differ"; exit 1; }
cmp -s "$OUT1/entry.txt" entry.txt \
  || { echo "FAIL: program output differs from entry.txt"; exit 1; }

python3 - "$OUT1/entry.txt" <<'PY'
import sys
path = sys.argv[1]
data = open(path, "rb").read()
text = data.decode("utf-8")  # raises if not UTF-8
assert 1 <= len(text) <= 200, "gate: %d chars" % len(text)
assert text.strip(), "gate: only white space"
assert "\n" not in text and "\r" not in text, "gate: not a single line"
print("gate: OK (%d chars, %d bytes)" % (len(text), len(data)))
PY

MODE=$(stat -c %a "$OUT1/entry.txt")
[ "$MODE" = "644" ] || { echo "FAIL: mode is $MODE, want 644"; exit 1; }

echo "PASS: deterministic, gate OK, mode 644"
