from __future__ import annotations
from dataclasses import dataclass
from typing import Iterable, List, Optional, Tuple
import random

N = 3  # 8-puzzle is 3x3

@dataclass(frozen=True, slots=True)
class State:
    """Immutable 8-puzzle state (row-major). 0 = blank."""
    tiles: Tuple[int, ...]  # length 9

    def __post_init__(self) -> None:
        if len(self.tiles) != N * N:
            raise ValueError("State.tiles must be length 9")
        if set(self.tiles) != set(range(N * N)):
            raise ValueError("State.tiles must contain numbers 0..8 exactly once")

    @property
    def blank(self) -> int:
        return self.tiles.index(0)

    def neighbors(self) -> List[State]:
        i = self.blank
        r, c = divmod(i, N)
        swaps = []
        if r > 0: swaps.append(i - N)      # up
        if r < N - 1: swaps.append(i + N)  # down
        if c > 0: swaps.append(i - 1)      # left
        if c < N - 1: swaps.append(i + 1)  # right

        out: List[State] = []
        for j in swaps:
            t = list(self.tiles)
            t[i], t[j] = t[j], t[i]
            out.append(State(tuple(t)))
        return out

    def pretty(self) -> str:
        lines = []
        for r in range(N):
            row = self.tiles[r*N:(r+1)*N]
            lines.append(" ".join("_" if x == 0 else str(x) for x in row))
        return "\n".join(lines)

def goal_state() -> State:
    return State((1,2,3,4,5,6,7,8,0))

def inversion_parity(state: State) -> int:
    """Return inversions mod 2, ignoring blank (0)."""
    arr = [x for x in state.tiles if x != 0]
    inv = 0
    for i in range(len(arr)):
        ai = arr[i]
        for j in range(i+1, len(arr)):
            if ai > arr[j]:
                inv += 1
    return inv % 2

def is_solvable(start: State, goal: State) -> bool:
    """For 3x3 8-puzzle: solvable iff inversion parity matches goal parity."""
    return inversion_parity(start) == inversion_parity(goal)

def random_solvable_from_goal(
    steps: int = 50,
    seed: Optional[int] = None,
    goal: Optional[State] = None
) -> State:
    """Guaranteed solvable: scramble the goal by random legal moves."""
    rng = random.Random(seed)
    cur = goal or goal_state()
    prev_tiles = None

    for _ in range(steps):
        nbrs = cur.neighbors()
        if prev_tiles is not None:
            nbrs2 = [s for s in nbrs if s.tiles != prev_tiles]
            if nbrs2:
                nbrs = nbrs2
        nxt = rng.choice(nbrs)
        prev_tiles, cur = cur.tiles, nxt

    return cur
