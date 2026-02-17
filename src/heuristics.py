from __future__ import annotations
from typing import Dict, Tuple
from .puzzle import State, N

def _goal_positions(goal: State) -> Dict[int, Tuple[int, int]]:
    pos: Dict[int, Tuple[int, int]] = {}
    for idx, tile in enumerate(goal.tiles):
        pos[tile] = divmod(idx, N)
    return pos

def misplaced_tiles(state: State, goal: State) -> int:
    """Count of tiles not in their goal position (ignore blank)."""
    return sum(
        1 for i, t in enumerate(state.tiles)
        if t != 0 and t != goal.tiles[i]
    )

def manhattan_distance(state: State, goal: State) -> int:
    """Sum of Manhattan distances of each tile to its goal position."""
    gpos = _goal_positions(goal)
    dist = 0
    for idx, t in enumerate(state.tiles):
        if t == 0:
            continue
        r, c = divmod(idx, N)
        gr, gc = gpos[t]
        dist += abs(r - gr) + abs(c - gc)
    return dist

def linear_conflict(state: State, goal: State) -> int:
    """
    'Other' heuristic: Manhattan + 2*(linear conflicts).
    Still admissible for 8-puzzle.
    """
    gpos = _goal_positions(goal)

    # base manhattan
    md = 0
    for idx, t in enumerate(state.tiles):
        if t == 0:
            continue
        r, c = divmod(idx, N)
        gr, gc = gpos[t]
        md += abs(r - gr) + abs(c - gc)

    conflicts = 0

    # row conflicts
    for r in range(N):
        row_tiles = []
        for c in range(N):
            t = state.tiles[r*N + c]
            if t == 0:
                continue
            gr, gc = gpos[t]
            if gr == r:
                row_tiles.append((c, gc))  # current col, goal col
        # count inversions by goal-col order
        for i in range(len(row_tiles)):
            for j in range(i+1, len(row_tiles)):
                if row_tiles[i][1] > row_tiles[j][1]:
                    conflicts += 1

    # col conflicts
    for c in range(N):
        col_tiles = []
        for r in range(N):
            t = state.tiles[r*N + c]
            if t == 0:
                continue
            gr, gc = gpos[t]
            if gc == c:
                col_tiles.append((r, gr))  # current row, goal row
        for i in range(len(col_tiles)):
            for j in range(i+1, len(col_tiles)):
                if col_tiles[i][1] > col_tiles[j][1]:
                    conflicts += 1

    return md + 2 * conflicts
