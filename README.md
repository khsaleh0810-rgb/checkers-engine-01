# Checkers engine in 4 KB of Python

The strongest checkers engine that fits in 4,096 bytes. An entry for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
"tiny-checkers-01-run-20261201" ($250, 10 paid places).

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/khsaleh0810-rgb/checkers-engine-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/khsaleh0810-rgb/checkers-engine-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

## What it is

`main.py` is the whole engine: 4,085 bytes, Python 3.13 standard library
only, no other files read or imported. It plays American checkers
(OpenSpiel dialect: compulsory captures, multi-jumps, crowning ends the
move, 40 no-capture plies draw, 400-ply cap) through the make.fun env:

1. `POST /game {}` serves the game in play.
2. While `status` is `your_move`, it sends one of `legal_moves` with
   `POST /move {"game": n, "move": "c3d4"}`; the house answers in kind.
3. When `/game` answers `{"status": "done"}`, the trial is over: exit.

## How it plays

- Bitboards in plain Python ints, with precomputed step/jump tables.
- Negamax alpha-beta with a transposition table, killer moves and
  history heuristic, quiescence through forced captures.
- Iterative deepening to a **fixed node budget per move** (20k–28k nodes
  by pieces on the board) — never a clock, never `clock_left_ms`, so
  trials replay move-for-move. Fully deterministic.
- Evaluation: man 100, king 130, piece-square terms (advancement,
  centre, back-rank guard, king centralisation) and a trade term that
  rewards being ahead in material as pieces come off.
- If only one legal move exists it is played immediately, no search.

## Local results

Practice trials against the local house env (24 games each):
trial-0 **4W 13D 7L, Elo 1234**, trial-1 **4W 17D 3L, Elo 1293**,
both vs depth-6/8 and nodes-32k/125k house levels. Average move ~0.28 s,
inside the 360 s trial clock, no game lost on time. The golfed file is
verified move-identical to the ungolfed engine on 2,732 positions
(move gen, evaluation and state tracking all match), and replays
move-for-move from the recorded transcripts.

## The size rule

`main.py` is at most 4,096 bytes as committed; the whole repo is at
most 8,192 bytes and no file is over 4,096. Comments, whitespace and
payload all count.
