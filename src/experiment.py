from __future__ import annotations
from dataclasses import dataclass
from typing import Callable, Dict, List, Tuple, Optional
import csv

from .puzzle import State, goal_state, random_solvable_from_goal, is_solvable
from .astar import astar, SearchResult
from .heuristics import misplaced_tiles, manhattan_distance, linear_conflict

@dataclass(slots=True)
class ExperimentRow:
    instance_id: int
    scramble_steps: int
    heuristic: str
    runtime_sec: float
    solution_length: int
    nodes_popped: int
    nodes_generated: int

def run_experiments(
    num_instances: int = 10,
    scramble_steps: int = 60,
    seed: int = 0
) -> Tuple[List[State], List[ExperimentRow]]:
    goal = goal_state()

    # make fixed instances so all heuristics see the same boards
    instances: List[State] = []
    for i in range(num_instances):
        start = random_solvable_from_goal(steps=scramble_steps, seed=seed + i, goal=goal)
        # sanity (should always be solvable because scrambled from goal)
        if not is_solvable(start, goal):
            raise RuntimeError("Generated an unsolvable instance (should not happen).")
        instances.append(start)

    heuristics = {
        "misplaced": misplaced_tiles,
        "manhattan": manhattan_distance,
        "linear_conflict": linear_conflict,
    }

    rows: List[ExperimentRow] = []
    for idx, start in enumerate(instances, start=1):
        for hname, hfun in heuristics.items():
            res: SearchResult = astar(start, goal, hfun)
            rows.append(ExperimentRow(
                instance_id=idx,
                scramble_steps=scramble_steps,
                heuristic=hname,
                runtime_sec=res.runtime_sec,
                solution_length=res.solution_length,
                nodes_popped=res.nodes_popped,
                nodes_generated=res.nodes_generated,
            ))
    return instances, rows

def write_results_csv(rows: List[ExperimentRow], csv_path: str) -> None:
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["instance_id","scramble_steps","heuristic","runtime_sec","solution_length","nodes_popped","nodes_generated"])
        for r in rows:
            w.writerow([r.instance_id, r.scramble_steps, r.heuristic, f"{r.runtime_sec:.6f}", r.solution_length, r.nodes_popped, r.nodes_generated])
