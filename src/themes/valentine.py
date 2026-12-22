from . import PINK, canvas, draw, finish


def render(frame: int, model: str, folder: str, language: str = "es") -> str:
    rows = canvas()
    big = (" ##   ## ", "#########", " ####### ", "  #####  ", "    #    ")
    small = ("", " ## ## ", "#######", " ##### ", "   #   ")
    pulse = frame % 4 in (0, 1)
    for y, line in enumerate(big if pulse else small):
        draw(rows, y, line, PINK if pulse else "238;57;97")
    return finish(rows, "Feliz San Valentín", PINK, model, folder, language)
