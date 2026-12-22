from . import CYAN, canvas, color, draw, finish


def render(frame: int, model: str, folder: str, language: str = "es") -> str:
    rows = canvas()
    green = "81;225;128"
    for y, land in enumerate(("0011100011110000", "1111000001100111", "0110001100000011")):
        width = (7, 9, 7)[y]
        for i in range(width):
            solid = land[(i + frame) % len(land)] == "1"
            rows[y + 1][6 - width // 2 + i] = color("#" if solid else "~",
                                                        green if solid else "72;151;255")
    draw(rows, 0, ".---.", CYAN)
    draw(rows, 4, "'---'", CYAN)
    return finish(rows, "Día de la Tierra", green, model, folder, language)
