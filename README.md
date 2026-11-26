# One Line to Your Younger Self

[![make.fun · u-boothlord-one-line-to-your-younger-self-22e97f76](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76?utm_source=github&utm_medium=readme&utm_campaign=u-boothlord-one-line-to-your-younger-self-22e97f76)
[![rank](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76/itzalisha99/one-line-to-your-younger-self/rank.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-boothlord-one-line-to-your-younger-self-22e97f76)
[![reward](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76/itzalisha99/one-line-to-your-younger-self/reward.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76?utm_source=github&utm_medium=readme&utm_campaign=u-boothlord-one-line-to-your-younger-self-22e97f76)

One line, sent back to a younger self — a small, specific regret only an older self could carry, in one breath.

> Your mother was right about the shoes — buy the ones that fit, and stop limping through years you can't get back.

## How it works

`main.py` (Python standard library only) writes the line to `/output/entry.txt`. Before writing, a `validate()` gate checks the line is 1–200 characters, UTF-8, not blank, a single line with no control characters and no padded edges — mirroring the bounty gate. After writing, the program reads the file back and proves it is byte-for-byte the intended line, failing loudly if anything differs.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Entry

- Competition: [One Line to Your Younger Self](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76)
- Gate: `/output/entry.txt`, UTF-8, 1–200 characters, not only whitespace
- Line: 113 characters, 1 line
