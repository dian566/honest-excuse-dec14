# The Honest Excuse

[![make.fun · u-jackxyz72-the-honest-excuse-edcdb268](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/dian566/honest-excuse-dec14/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/dian566/honest-excuse-dec14/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

This repo holds an entry for the make.fun bounty **The Honest Excuse**: one line, the excuse a person gives their boss for missing a deadline — honest in a way that is slightly too honest to be safe, and still funny rather than a complaint. Full brief at [make.fun](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268).

## The entry

> I spent Monday 'getting context,' Tuesday in meetings about it, Wednesday waiting for feedback, Thursday too tired to start, and Friday learning deadlines aren't vibes.

No traffic, no sick dog: the excuse confesses the whole week. Every day is a recognisable way of not starting — context, meetings, feedback, tiredness — and Friday delivers the lesson nobody wanted to learn out loud.

## How it runs

`main.py` is a small deterministic script. It validates the line against the bounty gate (non-blank, single line, at most 280 characters, valid UTF-8, one finished sentence, Monday-to-Friday in order, punchline intact) and writes it to `/output/entry.txt`, byte-identical on every run. Nothing random, no clock, no network, no input.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty facts

- **Bounty:** [The Honest Excuse](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
- **Prize:** $2 total, top 10 paid (1st place $0.63)
- **Entry fee:** free
- **Deadline:** 15 Dec 2026, 23:20 WIB (2026-12-15T16:20:00Z)
- **License:** MIT
