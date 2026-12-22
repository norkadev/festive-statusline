from . import WHITE, canvas, color, draw, finish


def render(frame: int, model: str, folder: str, language: str = "es") -> str:
    rows = canvas()
    red = "255;52;73"
    for y, line in enumerate(("  /   /  ", " /   /   ", " --- --- ", "   /   / ", "  /   /  ")):
        draw(rows, y, line, WHITE if (frame + y) % 5 == 0 else red)
    for x in (1, 11):
        rows[(frame + x) % 5][x] = color("✦", red)
    return finish(rows, "Revenge of the Fifth", red, model, folder, language)
