"""Write one poem about the last message never sent to /output/entry.txt.

Deterministic: no network, no randomness, no time. The poem is a fixed
string; the program only writes it out.
"""

import os

POEM = """The cursor blinked at 2 a.m.,
a lighthouse with no shore to warn.
I typed it all - the sorry, the ache,
the "I miss you" dressed up as a joke -
then watched the words go pale and thin
as my thumb hovered over Send, then Delete,
then nothing.

It lives there still, unsent, unborn,
a letter folded into the dark
of a phone that knows my thumbprint
better than you ever knew my name.
Some nights I open it to check
if it has learned to forgive me yet.
It hasn't. It never will.
It only waits, patient as rain,
for a courage I keep saving for tomorrow.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
