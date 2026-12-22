from . import GOLD, canvas, color, draw, finish


def render(frame: int, model: str, folder: str, language: str = "es") -> str:
    rows = canvas()
    green = "58;222;113"
    for y, line in enumerate((" ( ) ", "( )|( )", " ( ) ", "  |  ", "   \\ ")):
        draw(rows, y, line, green)
    x, y = ((6, 0), (8, 1), (6, 2), (4, 1))[frame % 4]
    rows[y][x] = color("✦", GOLD)
    return finish(rows, "Feliz San Patricio", green, model, folder, language)
