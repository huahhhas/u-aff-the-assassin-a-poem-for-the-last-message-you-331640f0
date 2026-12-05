#!/usr/bin/env python3
"""Write one original poem to entry.txt.

Deterministic, stdlib only, no network, no file reads.
Output path: $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
"""

import os

POEM = """2 a.m. The screen is the only light in the room,
and the cursor blinks where your name was.

I typed it all out once — I'm sorry, I miss you,
every word I rehearsed in the shower, and watched
the bubble rise and fall, rise, fall,
like something breathing underwater.

My thumb hovered over send till the screen went dark.
I woke it. Backspace. Backspace.
Letter by letter, until not even
the first letter of your name was left.

The phone saved it anyway. It always does.
Somewhere in a folder I will never open,
a ghost of a sentence waits, patient as dust,
for a morning that never comes.

I still open the thread to look
at the last thing you said, the way you look
at a house I used to live in — from the street,
hands in pockets, not knocking, not leaving.

Tonight I will type it again, watch it glow,
and let it go unsent — a small white flare
rising unseen, burning itself out
somewhere above the roof.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
