from __future__ import annotations
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Tuple
import heapq
import itertools
import time

from .puzzle import State

Heuristic = Callable[[State, State], int]

@dataclass(slots=True)
class SearchResult:
    found: bool
    path: List[State]
    runtime_sec: float
    solution_length: int
    nodes_popped: int  # 'removed from frontier' count
    nodes_generated: int

def reconstruct_path(came_from: Dict[State, State], end: State) -> List[State]:
    path = [end]
    cur = end
    while cur in came_from:
        cur = came_from[cur]
        path.append(cur)
    path.reverse()
    return path

def astar(start: State, goal: State, h: Heuristic) -> SearchResult:
    """Classic A*: f = g + h. Edge cost = 1 per move."""
    t0 = time.perf_counter()

    # Priority queue entries: (f, h, tie, state)
    pq: List[Tuple[int, int, int, State]] = []
    tie = itertools.count()

    g_score: Dict[State, int] = {start: 0}
    came_from: Dict[State, State] = {}

    h0 = h(start, goal)
    heapq.heappush(pq, (h0, h0, next(tie), start))

    nodes_popped = 0
    nodes_generated = 0

    while pq:
        f, hs, _, cur = heapq.heappop(pq)
        nodes_popped += 1

        if cur == goal:
            path = reconstruct_path(came_from, cur)
            dt = time.perf_counter() - t0
            return SearchResult(
                found=True,
                path=path,
                runtime_sec=dt,
                solution_length=len(path) - 1,
                nodes_popped=nodes_popped,
                nodes_generated=nodes_generated,
            )

        cur_g = g_score[cur]

        for nxt in cur.neighbors():
            nodes_generated += 1
            tentative_g = cur_g + 1
            if nxt not in g_score or tentative_g < g_score[nxt]:
                g_score[nxt] = tentative_g
                came_from[nxt] = cur
                hn = h(nxt, goal)
                heapq.heappush(pq, (tentative_g + hn, hn, next(tie), nxt))

    dt = time.perf_counter() - t0
    return SearchResult(
        found=False,
        path=[],
        runtime_sec=dt,
        solution_length=0,
        nodes_popped=nodes_popped,
        nodes_generated=nodes_generated,
    )
