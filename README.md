# 8-Puzzle — A* Heuristic Experiments (Python, OOP)

This matches the assignment requirements:
- Check **solvability** using inversion parity.
- Create **10 random solvable 8-puzzle instances**.
- Solve each instance using **A\*** with:
  1) misplaced tiles
  2) Manhattan distance
  3) another heuristic (Manhattan + Linear Conflict)
- Record (per run): **runtime (sec)**, **solution length**, and **nodes removed from the frontier**.

## Folder layout
```
8puzzle_oop/
  run.py
  requirements.txt
  src/
    puzzle.py
    heuristics.py
    astar.py
    experiment.py
    visualize.py
  outputs/
    results.csv              (created by experiment command)
    sample_solution_1.txt    (optional: save from terminal output)
    sample_solution_2.txt
```

## Setup
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# mac/linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

## Run experiments (10 instances × 3 heuristics = 30 A* runs)
```bash
python run.py experiment --n 10 --scramble 60 --seed 0 --out outputs/results.csv
```

## Solve one instance (prints every step)
Use a random solvable start (scrambled from goal):
```bash
python run.py solve --scramble 60 --seed 42 --heuristic manhattan
```

Or provide your own start state (9 integers, 0 is blank):
```bash
python run.py solve --start "7 2 4 5 0 6 8 3 1" --heuristic linear_conflict
```

## Visualize a solved path
```bash
python run.py solve --scramble 60 --seed 42 --heuristic manhattan --viz
```

A matplotlib window will animate the board from start to goal.
