from . import CYAN, GOLD, PINK, WHITE, canvas, color, draw, finish


def render(frame: int, model: str, folder: str, language: str = "es") -> str:
    rows = canvas()
    palette = (PINK, GOLD, CYAN, "143;233;117")
    for y, line in enumerate((".-===-.", "(     )", "(  ^  )", " '-+-' ", "|#|#|")):
        draw(rows, y, line, WHITE)
    for i, x in enumerate((4, 8)):
        rows[1][x] = color("✿", palette[(frame + i) % 4])
    for x in (2, 10):
        rows[2][x] = color("*", palette[(frame + x) % 4])
    return finish(rows, "Día de Muertos", PINK, model, folder, language)
