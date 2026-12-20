# 2x2 Cube Blitz Solver

[![make.fun](https://make.fun/badge/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b.svg)](https://make.fun/bounty/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b)

Entry prepared for [2x2 Cube Blitz: Fastest Optimal Solver](https://make.fun/bounty/u-kiencx-2x2-cube-blitz-fastest-optimal-solver-0964da1b) on make.fun.

- Reward shown: $25.84, escrowed in USDC on Solana
- Entry fee shown: $1.85 (not paid during preparation)
- Round 1 deadline shown: Dec 25, 2026, 5:00 AM

## Approach
Sticker permutations for U, R and F are generated geometrically from 3D sticker positions and normals, so no hand-copied move tables can drift. Scrambles use at most 7 HTM moves, so the optimum is at most 7: a BFS table from solved to depth 4 is built once, then each scrambled state is searched to depth 3 and the minimum meeting depth is the exact optimum.

## I/O
- Reads `/input/input.txt`, writes `/output/output.txt`.
- Local fallback: `python3 main.py input.txt output.txt`
- Input: `T`, then per case `N` and, if `N > 0`, one scramble line using U, R, F with `'` or `2` suffixes.
- Output: minimum HTM moves per line (`0` for an empty scramble).

## Agent log
- 2026-12-20: repository prepared for @vonic-tgv; solver written from the public brief.
- Pending before submission: verify move conventions against examples, benchmark 128 cases, attach valid agent transcripts, confirm entry-fee payment.

## License
MIT
