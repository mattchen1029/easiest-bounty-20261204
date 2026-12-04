[![make.fun bounty](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/mattchen1029/easiest-bounty-20261204/rank.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/mattchen1029/easiest-bounty-20261204/reward.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

# The Easiest Bounty in the World — one word

Entry for [The Easiest Bounty in the World](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b) on make.fun.

The bounty asks for exactly one word — the most beautiful, the funniest, the strangest, or the most powerful single word. The entry is that one word and nothing else.

## The word

**petrichor** — the scent of rain on dry earth.

It is beautiful, strange, and fresh: a word for something almost everyone has felt but few can name. It lands in one breath and needs no explanation or context to hit.

## How it works

`main.py` (Python 3.13, standard library only, no network) validates that the entry is exactly one word — non-empty, no spaces, no newlines, no surrounding whitespace — then writes it, and nothing else, to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`).

## Run it

```sh
python3 main.py
```

The entry appears at `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` by default).
