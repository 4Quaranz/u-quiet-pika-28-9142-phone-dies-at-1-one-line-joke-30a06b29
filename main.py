#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — make.fun
u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.

Writes one funny line about the moment a phone hits 1% and dies to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice writes
identical bytes. The line is written with no trailing newline, so the file
holds exactly the line and nothing else.
"""

import os
import sys

# The line: the phone dies at 1% in the middle of typing "I'm almost th—",
# so the sender's friends conclude something terrible happened. The panic
# is lived-in (everyone has typed a goodbye text at 1%), the turn is the
# missing-person report, and it lands in one breath.
LINE = (
    "My phone died at 1% right as I typed 'I'm almost th\u2014' "
    "\u2014 my friends have now filed a missing person report."
)


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"error: line is {len(LINE)} characters, must be 1-140",
              file=sys.stderr)
        return 1
    if "1%" not in LINE:
        print("error: line must be about the phone dying at 1%",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or not LINE.isprintable():
        print("error: line must have no leading/trailing space and "
              "only printable characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(dest, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    if len(written.encode("utf-8")) != 110:
        print("error: output must be exactly 110 bytes", file=sys.stderr)
        return 1
    print(written)
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
