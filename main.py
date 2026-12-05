#!/usr/bin/env python3
"""Write one original poem to /output/entry.txt.

A poem about a letter never mailed, kept folded in a coat pocket
through the seasons. Standard library only, deterministic, no network.
"""

import os

POEM = """The letter lives in the left pocket of my winter coat.
I wrote it in November, on lined paper torn from a notebook,
folded it three times, and never bought the stamp.

All winter it rode with me — to the corner shop, to work,
to the postbox on Marlowe Street that I pass every morning
and never once stop at. My hand knows the weight of it
the way it knows a phone, a key, a loose coin.

Spring came and the coat went to the back of the closet.
The letter stayed. The paper went soft at the creases.
The cheap blue ink went a little pale in the dark.

Yesterday I tried the coat on again, and there it was —
the envelope, thinner now, the address in my handwriting
for a house that has new curtains, a new name on the door.
I held it a moment longer than I needed to.

Then I put it back, and buttoned the coat.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
