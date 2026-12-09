# Best Excuse Wins

[![make.fun](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/Rezzrizz25/makefun-best-excuse-wins/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/Rezzrizz25/makefun-best-excuse-wins/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)

An entry for the [Best Excuse Wins](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9) bounty on [make.fun](https://make.fun/r/v4m1pbv2).

## What it does

`main.py` (Python 3, stdlib only, no network, fully deterministic) writes one
sentence — the funniest excuse for missing a deadline — to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` when that variable is
unset).

## The line

> I had it done on Tuesday, then I opened it to 'just check one thing' and now it's Thursday and I don't remember my own name.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
