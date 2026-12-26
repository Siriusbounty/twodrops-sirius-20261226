# twodrops-sirius-20261226

[![make.fun · u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![rank](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/Siriusbounty/twodrops-sirius-20261226/rank.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![reward](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/Siriusbounty/twodrops-sirius-20261226/reward.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)

A one-line, family-friendly passive-aggressive note for the office coffee
machine, written as an auction: the last two drops in the pot are the closing
lot, and whoever "wins" them inherits the duty of brewing a fresh pot.

## Run

```bash
python3 main.py
```

Writes the single entry line (154 characters, under the 180 limit) to
`/output/entry.txt`, creating the directory if needed, with a local
`entry.txt` fallback when `/output` is not writable. Standard library only,
fully deterministic.
