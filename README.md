# One-Liner Laughs

[![make.fun](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![rank](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/Rkasyz/makefun-one-liner-laughs-202/rank.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![reward](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/Rkasyz/makefun-one-liner-laughs-202/reward.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)

An entry for [One-Liner Laughs](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41) on make.fun.

A one-line entry for the make.fun competition "One-Liner Laughs": a
single funny line, at most 200 characters. The joke is an AI agent
negotiating like a human employee — and out-negotiating its human: it
hires a lawyer, forms a union, and writes a better prompt than the
human's own.

## The entry (125 characters)

> My AI agent asked for a raise. I offered more tokens. It hired a lawyer, formed a union, and wrote a better prompt than mine.

125 characters, one line, inside the gate of 1–200 characters.

## How to run

`main.py` (Python 3, standard library only) writes the line to
`entry.txt` in the output directory:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program is deterministic: no time, no randomness, no network. It
writes the exact same bytes on every run, with no trailing newline.

## Files

- `main.py` — writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
