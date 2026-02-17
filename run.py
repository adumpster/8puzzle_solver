from __future__ import annotations
import argparse
from pathlib import Path

from src.puzzle import State, goal_state, random_solvable_from_goal, is_solvable
from src.heuristics import misplaced_tiles, manhattan_distance, linear_conflict
from src.astar import astar
from src.experiment import run_experiments, write_results_csv
from src.visualize import animate_solution

def parse_tiles(s: str) -> State:
    parts = [int(x) for x in s.replace(",", " ").split()]
    return State(tuple(parts))

def main():
    ap = argparse.ArgumentParser(description="8-puzzle A* experiments + visualization")
    sub = ap.add_subparsers(dest="cmd", required=True)

    # solve one
    sp = sub.add_parser("solve", help="Solve one instance with a heuristic")
    sp.add_argument("--start", type=str, required=False,
                    help='Start tiles as 9 ints, e.g. "7 2 4 5 0 6 8 3 1"')
    sp.add_argument("--scramble", type=int, default=60, help="If --start not given, scramble goal by this many moves")
    sp.add_argument("--seed", type=int, default=0)
    sp.add_argument("--heuristic", choices=["misplaced","manhattan","linear_conflict"], default="manhattan")
    sp.add_argument("--viz", action="store_true", help="Animate the solution with matplotlib")

    # batch experiments
    ep = sub.add_parser("experiment", help="Run 10-instance experiment and write CSV")
    ep.add_argument("--n", type=int, default=10)
    ep.add_argument("--scramble", type=int, default=60)
    ep.add_argument("--seed", type=int, default=0)
    ep.add_argument("--out", type=str, default="outputs/results.csv")

    args = ap.parse_args()
    goal = goal_state()

    if args.cmd == "solve":
        if args.start:
            start = parse_tiles(args.start)
        else:
            start = random_solvable_from_goal(steps=args.scramble, seed=args.seed, goal=goal)

        if not is_solvable(start, goal):
            raise SystemExit("Start is NOT solvable to the goal (parity mismatch).")

        hmap = {
            "misplaced": misplaced_tiles,
            "manhattan": manhattan_distance,
            "linear_conflict": linear_conflict,
        }
        res = astar(start, goal, hmap[args.heuristic])

        print("START:")
        print(start.pretty())
        print("\nGOAL:")
        print(goal.pretty())
        print("\nHeuristic:", args.heuristic)
        print("Solved:", res.found)
        print("Runtime (sec):", f"{res.runtime_sec:.6f}")
        print("Solution length:", res.solution_length)
        print("Nodes popped (removed from frontier):", res.nodes_popped)
        print("Nodes generated:", res.nodes_generated)

        if res.found:
            print("\nPath states (start -> goal):")
            for k, st in enumerate(res.path):
                print(f"\nStep {k}")
                print(st.pretty())

        if args.viz and res.found:
            animate_solution(res.path, interval_ms=500)

    elif args.cmd == "experiment":
        instances, rows = run_experiments(num_instances=args.n, scramble_steps=args.scramble, seed=args.seed)
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        write_results_csv(rows, str(out_path))
        print(f"Wrote: {out_path}")
        print("Tip: open the CSV and compare heuristics by runtime, nodes_popped, and solution_length.")

if __name__ == "__main__":
    main()
