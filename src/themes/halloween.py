from . import GOLD, canvas, draw, finish


def render(frame: int, model: str, folder: str, language: str = "es") -> str:
    rows = canvas()
    orange = "255;143;40"
    draw(rows, 0, " /'", "103;210;85")
    for y, line in enumerate((" .-===-. ", "(       )", "( \\/-\\/ )", " '-===-' "), 1):
        draw(rows, y, line, orange)
    draw(rows, 2, "-   -" if frame % 8 in (6, 7) else "^   ^", GOLD)
    return finish(rows, "Happy Halloween!", orange, model, folder, language)
