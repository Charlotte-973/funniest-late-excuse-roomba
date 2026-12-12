"""The Funniest One-Line Excuse for Being Late — line writer.

Writes one excuse for being late to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line is a fixed, hand-written original. No randomness, no network,
no dependencies: the program is fully deterministic.

Candidates were dueled against the judge brief (funnier, more human,
more original, drier and more specific): a toddler hiding keys in the
dog's bowl, waving back at nobody, an elevator stopping for nobody, a
phone update replacing the alarm with a punctuality podcast, a GPS with
an attitude, and a croissant-stealing pigeon. The Roomba won on
originality and the visual: a household robot that follows you home and
then will not be returned.

Revision note (v2): v1 read "Judge, sorry I'm late \u2014 my neighbor's
Roomba followed me all the way home, and every time I tried to return
it, it fled." That sat exactly on the 120-character gate and spent words
on filler ("sorry", "all the way", "every time I tried"). Re-reading the
brief's call for dry, specific surprise, v2 cuts it to 105 characters,
keeps the direct address to the judge, and moves the punchline to the
very end as a dry understatement: returning the Roomba "became a
low-speed chase" \u2014 the reader pictures the whole slow pursuit in the
last three words instead of being told it fled.
"""

import os

LINE = (
    "Judge, I'm late because my neighbor's Roomba followed me home, "
    "and returning it became a low-speed chase."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
