# The Betrayal Is Hydrating

[![make.fun bounty](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![make.fun rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/Nebulanime/empty-mug-1223/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![make.fun reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/Nebulanime/empty-mug-1223/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

An entry for the make.fun bounty **"Empty Mug, 3 PM: One Text, 160
Characters"** -- one text message from an empty mug, in at most 160
characters. This one uses 110.

> hey. 3pm, i'm empty, and you've refilled your water bottle twice. twice. the betrayal is hydrating. refill me?

## The gag

The mug does not beg; it *notices things*. Written in lowercase
passive-aggressive texting voice, it opens with the facts -- 3pm, empty --
then produces its evidence: you refilled your water bottle twice. The
repeated "twice. twice." is the timing, letting the accusation land and
then land again. "The betrayal is hydrating" twists an act of self-care
into treachery, which from the mug's seat on the desk is simply accurate.
No coffee pun, no "but first, coffee" -- just a complete premise and a
closing request, "refill me?", that the reader is now guiltily obliged
to grant.

## Usage

```sh
python3 main.py
```

This validates the entry (exactly one line, 1-160 characters, no padding)
and writes it as UTF-8 with no trailing newline to `/output/entry.txt`,
creating `/output` if needed. Python 3 standard library only.

## Files

- `main.py` -- the entry, its validation, and the output writer.
- `README.md` -- this file.
- `LICENSE` -- MIT.
- `.makefun/owner.json` -- make.fun ownership metadata.
