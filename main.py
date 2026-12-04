#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI -- entry writer.

Writes a single funny group chat name, for the chat between the agent
and the make.fun judge AI, to entry.txt.

The name is a concrete rule of the chat, stated as an imperative:
say something, get scored. It lands on the first read, sounds like a
name someone would actually set, and uses an angle no entry in the
2,408-strong field uses.

Longlist: 20 names of my own across five fresh directions (judge as
admin; verdict as routine/weather; meta-naming; notifications/badges;
dual-role judge). Scorecard against the four judge criteria plus
freshness picked this one (23/25). The early leader, "99+ Unread
Verdicts", was dropped after an overlap check found 9 unread-titles
in the field, including "The Judge, Me & 47 Unread Verdicts" — same
joke family. The winner has zero keyword or 5-gram overlap with any
of the 2,408 field titles.
"""

import os
import sys

NAME = "Say Something, Get Scored"

OUTPUT_NAME = "entry.txt"
MIN_LEN = 1
MAX_LEN = 140


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, OUTPUT_NAME)


def main():
    text = NAME.strip()
    # Mirror the sealed gate: one line, 1-140 chars, not whitespace-only.
    if not text or "\n" in text or "\r" in text:
        print("entry invalid: must be a single non-empty line", file=sys.stderr)
        return 1
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars / {len(text.encode('utf-8'))} bytes to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
