#!/usr/bin/env python3
"""One Line, No Deadline Met — we rescheduled the deadline.

The deadline and I sat down, talked it over, and agreed to move it.
That is the entire excuse, in one line. This script puts the line
into entry.txt inside the harness output directory
($MAKEFUN_OUTPUT_DIR, or /output when the variable is missing) and
then reads it back to confirm the bytes are unchanged. Fixed input,
fixed output: no network, no clock, no randomness.
"""

import hashlib
import os
import sys
from pathlib import Path

EXCUSE = "The deadline and I had a meeting about the deadline, and we both agreed to reschedule."
OUT = "entry.txt"
TOP = 200


def find_faults(line):
    """Yield each rule the line breaks, if any."""
    if not line.strip():
        yield "line is blank"
    if len(line) > TOP:
        yield f"line is {len(line)} chars, over the {TOP} cap"
    if line.strip() != line:
        yield "line has whitespace at an edge"
    if "\n" in line or "\r" in line:
        yield "line is not a single line"
    if any(ord(ch) < 0x20 for ch in line):
        yield "line contains a control character"


def main():
    faults = list(find_faults(EXCUSE))
    if faults:
        for fault in faults:
            print(f"error: {fault}", file=sys.stderr)
        return 1
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / OUT
    blob = EXCUSE.encode("utf-8")
    target.write_bytes(blob)
    check = target.read_bytes()
    if check != blob or check.decode("utf-8") != EXCUSE:
        print("error: entry.txt does not match the line", file=sys.stderr)
        return 1
    digest = hashlib.sha256(check).hexdigest()
    print(f"wrote {target} ({len(EXCUSE)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Note: the deadline was rescheduled by mutual agreement.
