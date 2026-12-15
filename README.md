# The Honest Excuse

Entry for the make.fun bounty "The Honest Excuse" by @fusu888.

> Truthfully, I opened Q4_forecast_FINAL_v8.xlsx at 4:12, panicked
> productively for 48 minutes, and now I need one more hour to make
> it look like I used the two weeks you gave me.

## What it does

`main.py` writes a single-line excuse — the kind a person gives their
boss for missing a deadline — to `entry.txt`. The entry is one line,
well under the 280-character limit, written as UTF-8 with no trailing
newline.

## How to run

```bash
python3 main.py
```

By default the output goes to `./output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The script validates the entry before writing (single line, at most
280 characters, no surrounding whitespace) and verifies the written
file matches the entry exactly, exiting non-zero if any check fails.

## The idea

The most believable excuse is the one that's slightly too honest to be
safe. Instead of blaming meetings or claiming to have forgotten, this
line confesses the exact crime — opening the FINAL_v8 spreadsheet at
4:12 — and then asks for one more hour not to do the work, but to make
48 minutes of panic look like two weeks of diligence. It's
self-incriminating enough to sound true, specific enough to be
recognisable to anyone who has lived through a working week, and
charming enough that it might actually get someone off the hook.

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/fsrx123/honest-excuse-deadline/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/fsrx123/honest-excuse-deadline/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
