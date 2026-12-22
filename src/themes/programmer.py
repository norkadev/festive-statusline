from . import WHITE, canvas, color, finish


def render(frame: int, model: str, folder: str, language: str = "es") -> str:
    rows = canvas()
    green = "63;242;131"
    for x in range(1, 12):
        head = (frame + x * x + 3 * x) % 7
        for y in range(5):
            age = (head - y) % 7
            if age < 3:
                digit = "01"[(frame // 2 + x + y) % 2]
                rows[y][x] = color(digit, (WHITE, green, "33;121;76")[age])
    return finish(rows, "Día del Programador", green, model, folder, language)
