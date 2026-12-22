from . import CYAN, canvas, color, finish

WAVE = (2, 2, 1, 0, 1, 2, 3, 4, 3, 2, 2, 2, 2)


def render(frame: int, model: str, folder: str, language: str = "es") -> str:
    rows = canvas()
    for x in range(13):
        y = WAVE[(x - frame) % 13]
        if y in (0, 4):
            rows[y][x] = color("●", CYAN)
        else:
            rows[y][x] = color("·", "106;166;238" if y == 2 else "85;203;249")
    return finish(rows, "Claude Code", CYAN, model, folder, language)
