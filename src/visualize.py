from __future__ import annotations
from typing import List, Optional
import matplotlib.pyplot as plt
from matplotlib import animation

from .puzzle import State, N

def animate_solution(path: List[State], interval_ms: int = 500, save_path: Optional[str] = None):
    """Matplotlib animation of a solution path."""
    fig, ax = plt.subplots()
    ax.set_xlim(0, N)
    ax.set_ylim(0, N)
    ax.set_aspect("equal")
    ax.axis("off")

    # draw grid
    for i in range(N + 1):
        ax.plot([0, N], [i, i])
        ax.plot([i, i], [0, N])

    texts = [[ax.text(c + 0.5, N - r - 0.5, "", ha="center", va="center", fontsize=24)
              for c in range(N)] for r in range(N)]

    title = ax.text(0.5, 1.03, "", transform=ax.transAxes, ha="center", va="bottom")

    def draw_state(s: State, step: int):
        title.set_text(f"Step {step}/{len(path)-1}")
        for r in range(N):
            for c in range(N):
                t = s.tiles[r*N + c]
                texts[r][c].set_text("" if t == 0 else str(t))

    def init():
        draw_state(path[0], 0)
        return [title] + [texts[r][c] for r in range(N) for c in range(N)]

    def update(frame):
        draw_state(path[frame], frame)
        return [title] + [texts[r][c] for r in range(N) for c in range(N)]

    anim = animation.FuncAnimation(fig, update, init_func=init, frames=len(path),
                                   interval=interval_ms, blit=True, repeat=False)

    if save_path:
        # requires ffmpeg for mp4; gif works with pillow
        if save_path.lower().endswith(".gif"):
            anim.save(save_path, writer="pillow", fps=max(1, 1000//interval_ms))
        else:
            anim.save(save_path, fps=max(1, 1000//interval_ms))

    plt.show()
