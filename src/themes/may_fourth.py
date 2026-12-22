from . import CYAN, GOLD, WHITE, canvas, color, finish

RED = "255;70;88"


def render(frame: int, model: str, folder: str, language: str = "es") -> str:
    rows = canvas()
    phase = frame % 8
    for y, row in enumerate(rows):
        # Las estrellas laterales protegen la sangría de cada línea.
        row[0] = color("+" if y == phase else ".", "112;147;214")
        row[12] = color("+" if y == 7 - phase else ".", "112;147;214")
        if y == 2:
            row[6] = color("✦*✦+✦*✦+"[phase], WHITE)
            continue
        row[4 + y] = color("\\" if y < 4 else "#", RED if y < 4 else WHITE)
        row[8 - y] = color("/" if y < 4 else "#", CYAN if y < 4 else WHITE)

    # Chispas que salen del punto de contacto.
    distance = 1 + phase % 4
    for side in (-1, 1):
        rows[2][6 + side * distance] = color("*+·."[distance - 1], GOLD)
    return finish(rows, "May the Fourth be with you!", GOLD, model, folder, language)
