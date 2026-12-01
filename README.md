# Tiny Checkers — 4KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/lively-lynx-26/tiny-checkers-01-v1/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/lively-lynx-26/tiny-checkers-01-v1/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in under 4,096
bytes of Python 3.13 standard library, in a single file: `main.py`.

- Bitboard board (four 32-bit ints), principal variation search with a
  transposition table, quiescence on forced captures, iterative deepening
  to a fixed node budget (never a clock, so replays match move for move).
- Evaluation: material (man 100, king 170) plus man advancement, a
  back-rank guard bonus, and a king centre term.
- It plays a whole trial through the env at `MAKEFUN_ENV_URL`
  (`POST /game`, `POST /move`), within 360 s of thinking for 24 games.

Built from scratch for
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201)
on make.fun. MIT licensed.
