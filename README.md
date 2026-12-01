# Tiny Checkers Engine

A checkers engine in one Python file of at most 4,096 bytes, written for
[make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201).

![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/metawo14/tiny-checkers-01/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/metawo14/tiny-checkers-01/reward.svg)

`main.py` plays 8x8 English draughts in the OpenSpiel dialect (compulsory
captures, multi-jumps, crowning ends the move) against the trial
environment over HTTP. It uses a compact 32-square board, an alpha-beta
search to a fixed node budget per move with a transposition table, killer
moves, a history table and a quiescence search over captures, and evaluates
by material (man 100, king 300) plus advancement, back-rank and centre
bonuses. It is fully deterministic: fixed node counts, no clock, no
unseeded randomness. Standard library only.

## License

MIT — see [LICENSE](LICENSE).
