#!/usr/bin/env python3
"""Duskline Alarm Alibi — one line said to an alarm clock.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
The bargain: one snooze bought with tonight's early bedtime, plus a
ready-made alibi if work asks. Two half-asleep lies, muttered deadpan,
neither of which tomorrow-me will honour.
"""
import os
import sys

LINE = (
    "One snooze and tonight I'm in bed by ten; if work asks, "
    "you never rang, I was in the shower, and this never happened."
)


def main() -> int:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    repo = os.path.realpath(os.path.dirname(os.path.abspath(__file__)))
    out_real = os.path.realpath(out)
    if out_real == repo or out_real.startswith(repo + os.sep):
        print("error: output dir must not be inside the repo", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 160 or "\n" in LINE or not LINE.strip():
        print("error: line fails the 1-160 character gate", file=sys.stderr)
        return 1
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError as exc:
        print("error: cannot write entry.txt: %s" % exc, file=sys.stderr)
        return 1
    print("wrote entry.txt (%d characters)" % len(LINE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
