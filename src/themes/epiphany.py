from . import CYAN, GOLD, PINK, WHITE, canvas, color, finish

CROWN = ("      ★      ",
         "  ●  / \\  ●  ",
         "  |\\/ ● \\/|  ",
         "  | ● + ● |  ",
         "  +=======+  ")


def render(frame: int, model: str, folder: str, language: str = "es") -> str:
    rows = canvas()
    for y, line in enumerate(CROWN):
        for x, char in enumerate(line):
            if char == " ":
                continue
            rgb = GOLD
            if char == "●":
                rgb = (PINK, CYAN, "76;240;159")[(x + y) % 3]
                if (frame + x + y) % 5 == 0:
                    char, rgb = "✦", WHITE
            elif y == 4 and x == 3 + frame % 7:
                rgb = WHITE
            rows[y][x] = color(char, rgb)
    return finish(rows, "Feliz Día de Reyes 👑", GOLD, model, folder, language)
