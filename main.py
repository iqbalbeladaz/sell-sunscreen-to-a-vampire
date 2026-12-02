#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire.

Entry for the make.fun bounty
u-azazex-sell-sunscreen-to-a-vampire-77171bae.

The program holds a shortlist of one-line pitches that sell sunscreen to
a vampire, scores each one with a small editorial rubric, and writes the
best-scoring valid line (1-199 characters, a single line, not only white
space) to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The rubric follows the judge's brief, most important first: the line
must sell sunscreen to a vampire with both unmistakable in it; then it
must be funny from a sharp twist on the vampire's problem rather than a
bolted-on pun; then convincing enough that the vampire would actually
buy; then original — a fresh angle, not the standard coffin, mirror or
garlic joke; then tight craft, one clean breath.

The scoring is deliberately simple and fully deterministic: every
candidate carries an editorial score assigned when it was written, and
the program only ever picks the highest-scoring candidate that passes
the gate. Two runs therefore write byte-identical output.

Python 3.13, standard library only, no network, no environment secrets.
"""

import os
import sys

MAX_CHARS = 199

# Each candidate: the pitch itself and an editorial score out of 10,
# judged on the bounty brief (sells sunscreen to a vampire, funny,
# convincing, original, tight).
CANDIDATES = [
    {
        "text": (
            "Your coffin has a lid. The beach doesn't. SPF 100, so you "
            "can finally attend the daytime wedding you RSVP'd 'yes' to "
            "in 1847 \u2014 and leave in one piece."
        ),
        "score": 9.5,
        "note": (
            "Winner: a fresh, concrete reason to buy — a daytime wedding "
            "the vampire committed to 179 years ago. The coffin/beach "
            "contrast opens the joke, the RSVP lands it, and 'leave in "
            "one piece' is the purchase payoff. No mirror or garlic in "
            "sight."
        ),
    },
    {
        "text": (
            "You survived eight centuries without a tan \u2014 don't let "
            "one sunrise ruin the streak. SPF 100: the only reason the "
            "old ones ever leave the house before midnight."
        ),
        "score": 9.0,
        "note": (
            "Strong: 'ruin the streak' turns survival into a record "
            "worth protecting, and 'the old ones' is vampire culture, "
            "not a joke about coffins."
        ),
    },
    {
        "text": (
            "Six hundred years of dodging the sun, and one sunrise still "
            "ends you. SPF 100: eternity with beach access. Buy it "
            "before brunch does."
        ),
        "score": 8.5,
        "note": (
            "Tight and punchy; 'eternity with beach access' is a good "
            "closer, but the setup is a touch generic."
        ),
    },
    {
        "text": (
            "You've outlived empires, plagues, and every ex. Don't let a "
            "Tuesday sunrise be the thing that finally gets you. SPF "
            "100: eternity, with beach access."
        ),
        "score": 8.5,
        "note": (
            "The 'Tuesday sunrise' specificity is funny and the scale "
            "joke works, but it shares its closer with another "
            "candidate and the buy motive is weaker."
        ),
    },
    {
        "text": (
            "Every vampire has a nemesis. Yours rises at 6 a.m. SPF 100: "
            "eight hours of daylight, zero combustion, one very smug "
            "vampire at the beach."
        ),
        "score": 8.5,
        "note": (
            "Fresh angle — the sun as a scheduled nemesis — and a "
            "delightful closer, but 'zero combustion' is doing more "
            "work than the pitch itself."
        ),
    },
    {
        "text": (
            "Immortality is no good if you spend it indoors. SPF 100 "
            "lets you walk into daylight like you own it \u2014 after "
            "six hundred years, you should."
        ),
        "score": 8.0,
        "note": (
            "Confident voice and a real benefit (daylight as yours), "
            "but the laugh is gentle rather than sharp."
        ),
    },
    {
        "text": (
            "Daylight is the only ex you can never ghost \u2014 it finds "
            "you every single morning. SPF 100: the breakup your skin "
            "has been begging for since 1847."
        ),
        "score": 7.5,
        "note": (
            "A fresh metaphor (the sun as an ex that keeps showing up), "
            "but the buy motive is muddled: a breakup with daylight is "
            "not quite a reason to buy lotion."
        ),
    },
    {
        "text": (
            "Garlic repels you. The sun kills you. Only one of them has "
            "a lotion for it \u2014 SPF 100: immortality's first "
            "moisturizer, now in a coffin-friendly tube."
        ),
        "score": 7.5,
        "note": (
            "Neat contrast, but it leans on the garlic joke the judge "
            "explicitly calls standard, and the tube gag is bolted on."
        ),
    },
    {
        "text": (
            "You can't see yourself in the mirror, but the sun can see "
            "you. SPF 100: the one way to do brunch outdoors without "
            "bursting into flames."
        ),
        "score": 7.0,
        "note": (
            "A real twist on the mirror problem, but the mirror joke is "
            "one the judge has heard twice, and the closer is familiar."
        ),
    },
]


def is_valid(text):
    """The bounty gate: 1-199 characters, one line, not only white space."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def pick_best(candidates):
    """Highest editorial score among gate-valid candidates.

    Ties break toward the shorter text, then toward the earlier entry in
    the list, so the choice is fully deterministic: the same shortlist
    always yields the same line, byte for byte.
    """
    valid = [c for c in candidates if is_valid(c["text"])]
    if not valid:
        raise ValueError("no candidate passes the 1-199 character gate")
    valid.sort(key=lambda c: (-c["score"], len(c["text"])))
    return valid[0]


def main():
    chosen = pick_best(CANDIDATES)
    text = chosen["text"]

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    print(text)
    print(f"[{len(text)} characters, {len(text.encode('utf-8'))} bytes, "
          f"score {chosen['score']}/10 -> {out_path}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
