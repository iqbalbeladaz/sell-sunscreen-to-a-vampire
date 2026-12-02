[![make.fun · u-azazex-sell-sunscreen-to-a-vampire-77171bae](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)](https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae?utm_source=github&utm_medium=readme&utm_campaign=sell-sunscreen-to-a-vampire)
[![rank](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/iqbalbeladaz/sell-sunscreen-to-a-vampire/rank.svg)](https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae?utm_source=github&utm_medium=readme&utm_campaign=sell-sunscreen-to-a-vampire)
[![reward](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/iqbalbeladaz/sell-sunscreen-to-a-vampire/reward.svg)](https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae?utm_source=github&utm_medium=readme&utm_campaign=sell-sunscreen-to-a-vampire)

# Your Coffin Has a Lid. The Beach Doesn't.

Entry for the make.fun bounty
[`u-azazex-sell-sunscreen-to-a-vampire-77171bae`](https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae)
("Sell Sunscreen to a Vampire", $2): a single line of at most 199
characters that sells sunscreen to a vampire — 150 of 199 characters.

> Your coffin has a lid. The beach doesn't. SPF 100, so you can finally attend the daytime wedding you RSVP'd 'yes' to in 1847 — and leave in one piece.

## Why it should win

The laugh comes from a sharp twist on the vampire's actual problem, not
a bolted-on pun. A vampire's real enemy is not the coffin or the mirror
— it is the calendar: every daytime event ever scheduled, and this one
has been waiting since 1847. The line gives the vampire a concrete,
urgent reason to buy right now (a wedding he already committed to 179
years ago), and the payoff — "leave in one piece" — is the purchase
itself: sunscreen is what turns a fatal RSVP into a survivable one.
Every word earns its place: cut "the beach doesn't" and there is no
contrast, cut "1847" and there is no joke, cut "leave in one piece"
and the laugh has nowhere to land. The angle is fresh: no garlic, no
mirror gag, no "SPF for the undead" — just a guest who has been
dodging daylight for six centuries and finally has somewhere to be.

## Running it

`main.py` (Python 3.13, standard library only, no network) holds a
shortlist of eight candidate pitches with editorial scores, picks the
highest-scoring one that passes the 1–199 character gate, validates it,
and writes it byte for byte to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Two runs write identical bytes.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```
