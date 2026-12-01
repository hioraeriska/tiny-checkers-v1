# tiny-checkers-v1

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hioraeriska/tiny-checkers-v1/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hioraeriska/tiny-checkers-v1/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python — entry for the [make.fun](https://make.fun) bounty `tiny-checkers-01-run-20261201` (8x8 English draughts, OpenSpiel rules).

## Engine

`main.py` (3,974 bytes, Python stdlib only) is a bitboard negamax engine:

- Bitboard move generation with precomputed step/jump tables; multi-jumps, compulsory captures, crowning.
- Negamax alpha-beta with capture quiescence, iterative deepening to a fixed **12,000-node** budget (deterministic — no clock, no randomness, so replays reproduce moves exactly).
- Move-only transposition table, 1 killer per ply, history ordering, piece-square eval (man 100 / king 200, house-style advance/centre/edge/back-rank terms, trade term).
- Speaks the trial env over HTTP (`MAKEFUN_ENV_URL`): `POST /game`, `POST /move`, plays every game to the end.

## Practice results

- Trial 0 (v1, ND=6000): Elo 779 — 5W / 9D / 10L over 24 games.
- Trial 1 (v1, ND=6000): Elo 965 — 7W / 9D / 8L over 24 games.
- Trial 2 (v2, full transposition table + ND=12000): Elo 722 — 4 losses to depth-2; self-play showed the full table regresses, so v3 reverts to the move-only table at ND=12000.
- Trial 3 (v3, move-only table + ND=12000): see HANDOFF.

All 1,248+ moves in every trial were legal; average ~0.1–0.19 s/move, max < 0.9 s (10 s/move limit, 360 s trial clock).

## License

MIT — see [LICENSE](LICENSE).
