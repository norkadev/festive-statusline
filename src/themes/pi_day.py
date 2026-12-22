from . import CYAN, GOLD, canvas, draw, finish


def render(frame: int, model: str, folder: str, language: str = "es") -> str:
    rows = canvas()
    digits = "14159265358979323846264338327950288419716939937510"
    start = frame % len(digits)
    for y, line in enumerate(("=========", "  |   |  ", "  |   |  ", " /    +  ")):
        draw(rows, y, line, CYAN)
    draw(rows, 4, (digits * 2)[start:start + 9], GOLD)
    return finish(rows, "Día de Pi  π = 3.14…", CYAN, model, folder, language)
