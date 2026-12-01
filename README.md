![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
[![make.fun rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kaamuhdi/checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kaamuhdi/checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Checkers 4K

A tiny English draughts (checkers) engine in one file of Python 3.13 standard
library, under 4,096 bytes. Entry for the [make.fun "The strongest checkers
engine in 4 KB of Python" bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
(`tiny-checkers-01-run-20261201`).

## How it plays

`main.py` talks to the trial env at `MAKEFUN_ENV_URL`: it asks for the game in
play, answers each position with a move, and exits when the trial is over.

- **Board:** the 32 dark squares as a bytearray; bit-clean move generation
  with mandatory multi-jumps, kings moving and jumping in all four diagonal
  directions, crowning ending the move.
- **Search:** alpha-beta with principal variation search and late move
  reduction, iterative deepening to a fixed node budget (never a clock), a
  small transposition table, killer moves and a history heuristic, and a
  capture-only quiescence search so no leaf hangs on a forced capture.
- **Evaluation:** material (man 100, king 300), piece-square terms for men
  (rank advancement, centre, back-rank guard) and kings (centralisation),
  plus a small tempo term.
- **Determinism:** fixed node budget, no wall clock, no unseeded randomness —
  the same position always gets the same move, so a trial replays
  byte-for-byte.

## Files

- `main.py` — the whole engine (≤ 4,096 bytes)
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
