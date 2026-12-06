# One Line Only: The Late-for-Work Excuse Contest

[![make.fun · u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/GENTLE-GIANT-18/late-work-excuse/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/GENTLE-GIANT-18/late-work-excuse/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)

An entry for make.fun's "One Line Only: The Late-for-Work Excuse Contest".
The brief asks for one line explaining why the worker is late, and a
comedy judge compares the excuses two at a time, picking the funnier one
— fresh excuses beat the old traffic, alarm and flat-tyre clichés.

This entry skips the clichés entirely: the worker is late because the
smart home has unionised. The coffee machine is on strike and the front
door is in negotiations, so the whole house is a picket line and the
worker cannot even get out of it. The joke lands in one breath, and the
household gadgets each play a part in it.

## The gate

The sealed scorer only accepts an entry of 1 to 120 characters. The line
in `entry.txt` is 119 characters, so it fits the gate with one character
to spare, and it is a single line, as the brief requires.

## Running it

```sh
python3 main.py   # writes the entry to /output/entry.txt
```

That copies the excuse from `entry.txt` to `/output/entry.txt`, which is
the path the scorer reads. The program never edits the excuse itself,
and it refuses to deliver a blank or over-long line.
