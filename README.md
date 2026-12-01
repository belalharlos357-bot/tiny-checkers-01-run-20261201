[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/belalharlos357-bot/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/belalharlos357-bot/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# tiny-checkers

An 8x8 English draughts engine in a single 4,096-byte Python file, written
for the [tiny-checkers](https://make.fun/bounty/tiny-checkers-01-run-20261201)
bounty on make.fun. Standard library only, deterministic: every move comes
from a fixed node budget, never from a clock or unseeded randomness.

## Engine

Negamax alpha-beta with PVS, a transposition table, two killer moves per ply
plus a history table, and iterative deepening on a fixed 25,000-node budget
per move (12,500 once 20 plies have passed without a capture). Captures are
searched through quiescence so a leaf never has a forced capture pending.
Moves are generated from precomputed step/jump tables over the 32 dark
squares, with make/unmake and an undo record. Evaluation is material
(man 100, king 300) plus piece-square terms (men advance, back-rank guard,
king centrality), scaled up for the side ahead as pieces come off the board,
so a leading side trades toward the win instead of shuffling into a draw.

## Verification (kit scorer, local practice trials)

- Trial 0: Elo 948 — 9 wins, 8 draws, 7 losses in 24 games, 0 time losses.
- Trial 1: Elo 1,068 — 8 wins, 11 draws, 5 losses in 24 games, 0 time losses.
- Mean practice Elo about 1,008; house baseline checkers-lite is about 411.
- Clock use about 135 s of the 360 s trial clock; longest single move 312 ms
  against the 10,000 ms move limit.
- Move generation and make/unmake checked against the kit env on every
  served position (0 mismatches) and on hand-built capture, multi-jump and
  crowning positions.

## Run

`python3 main.py` with `MAKEFUN_ENV_URL` pointing at the trial env. It plays
`/game` then `/move` until the trial reports done.
