from . import CYAN, canvas, draw, finish


def render(frame: int, model: str, folder: str, language: str = "es") -> str:
    rows = canvas()
    joke = frame % 8 >= 4
    rgb = CYAN if joke else "255;98;90"
    for y, line in enumerate(("+-------+", "| ^   ^ |" if joke else "| !   ! |",
                              "|  \\_/  |" if joke else "|  /-\\  |",
                              "+-------+", " OK  " if joke else "ERROR")):
        draw(rows, y, line, rgb)
    greeting = "¡Era broma!" if joke else "Error de compilación ;)"
    return finish(rows, greeting, rgb, model, folder, language)
