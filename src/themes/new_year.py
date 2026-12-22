from . import CYAN, GOLD, PINK, WHITE, canvas, color, finish

PALETTE = (GOLD, CYAN, PINK)


def render(frame: int, model: str, folder: str, language: str = "es") -> str:
    rows = canvas()
    for index, center in enumerate((3, 9)):
        cycle, phase = divmod(frame + index * 3, 7)
        rgb = PALETTE[(cycle + index) % 3]
        if phase < 2:
            rows[4 - phase][center] = color("|", rgb)
        elif phase == 2:
            rows[2][center] = color("✦", WHITE)
        else:
            radius = 1 if phase == 3 else 2
            for dx, dy in ((-1, -1), (0, -1), (1, -1), (-1, 0),
                           (1, 0), (-1, 1), (0, 1), (1, 1)):
                x = center + dx * radius
                y = 2 + dy * radius + int(phase == 6)
                if y < 5:
                    rows[y][x] = color("+✦·."[phase - 3], rgb)
            if phase < 5:
                rows[2][center] = color("★", WHITE)
    return finish(rows, "¡Feliz Año Nuevo! 🎆", GOLD, model, folder, language)
