# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![make.fun · rank](https://make.fun/badge/tiny-checkers-01-run-20261201/belalharlos357-bot/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![make.fun · reward](https://make.fun/badge/tiny-checkers-01-run-20261201/belalharlos357-bot/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A compact 8x8 English draughts (checkers) engine in a single 4,065-byte Python file (`main.py`, stdlib only, no network, deterministic).

## How it plays

- **Search**: negamax alpha-beta with principal-variation search (PVS), a transposition table, killer moves and history heuristic, iterative deepening with a fixed node budget (3,500 nodes/move, halved in quiet endgames), and capture quiescence (never stops on a position where a capture is available).
- **Move generation**: precomputed step/jump tables over the 32 dark squares; captures are compulsory, multi-jumps must continue with the same piece, and a man reaching the far rank is crowned and the move ends.
- **Evaluation**: material (man 100, king 300) plus piece-square values — advancement, centre control and king centralisation. Deterministic tie-breaking keeps generation order on equal scores.
- **Protocol**: speaks the competition environment protocol (`/game`, `/move`) over HTTP; plays one move per request within the 10 s/move and 360 s/trial clocks.

## Local verification

- Move generation cross-checked against the reference `checkers-lite` engine on 3,152 random positions: 0 mismatches.
- Search cross-checked against brute-force minimax at depths 2–3 on 60 positions: 0 mismatches.
- Direct match vs a 12 KB reference engine with the same node budget (8 games, alternating colours): 1 win, 4 draws, 3 losses (~89 Elo behind the reference).
- Practice trial 0 (kit scorer, adaptive gauntlet): see the trial log in the repo history.
