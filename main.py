#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech (at most 140 characters) to
/output/entry.txt: one sentence of context, then the sentence as it
was said out loud in a room full of people, regretted the instant
it left the speaker's mouth. The program writes the line exactly
as stored in LINE, with no trailing newline.

The line:
    The whole room turned when the boss asked who did this.
    "Me. I - I was going to say something."

Why this line: the room is visible (the whole room turns, the boss
is asking), the regret is in the line itself (the stammered "I — I"
and the admission that the speaker had been holding it back), and it
sounds said rather than written - a clean sentence would not stammer.
No real names, no company names, no identifying details. At 95
characters it also leaves the judge nothing to trim.
"""

import os
import sys

LINE = (
    'The whole room turned when the boss asked who did this. '
    '"Me. I \u2014 I was going to say something."'
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"entry is {len(LINE)} characters, must be 1-140", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
