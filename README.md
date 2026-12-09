# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Richat1801/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Richat1801/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the make.fun competition [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) (`u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142`).

## What it does

`main.py` reads a batch of grid mazes from `/input/<id>.in` and writes one line per maze to `/output/<id>.out`: the minimum number of 4-directional steps from `S` to `E`, or `-1` if unreachable. It is an exact breadth-first search, written for speed: a flat bytearray grid padded with walls, the wall map folded into the visited array with a single C-level `translate`, integer-index frontiers (no coordinate tuples, dicts, or sets in the hot path), the whole input read at once, all answers written at once.

## How to run

```sh
python3 main.py <input-file> <output-file>
```

Python 3.13, standard library only, no network. In grading the program finds the single `.in` file under `/input` itself and writes `/output/<id>.out`; with no `/input` directory it takes the input/output paths from the command line (or stdin/stdout when no paths are given).

## Timing (local, Python 3.12, this VM — wall time including interpreter startup)

| input | cells | median |
|---|---|---|
| practice test (`p1-practice`, 40 mazes) | ~212,000 | 0.061 s |
| worst case: 17 open 120x120 mazes | 244,800 | 0.100 s |
| worst case: 17 serpentine 120x120 mazes | 244,800 | 0.084 s |
| worst case: 17 unreachable-pocket 120x120 mazes | 244,800 | 0.103 s |

All well under the 0.75 s per-test cap, with margin for the slower grader.
