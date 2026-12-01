# Tiny Checkers — 4 KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/funtoons/tiny-checkers-01-v1/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/funtoons/tiny-checkers-01-v1/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in one file
of standard-library Python, at most 4,096 bytes. Entry for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` plays a trial through the env at `MAKEFUN_ENV_URL` (`POST /game`,
`POST /move`): alpha-beta search with iterative deepening to a fixed node
budget (20,000 nodes a move, 30,000 in the endgame), a transposition table,
quiescence through every forced capture, move ordering (TT move, captures,
crowning, killers, history) and a material + piece-square evaluation.
Fully deterministic: fixed node counts, no clock, no unseeded randomness.

Run it with the env URL set:

    MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
