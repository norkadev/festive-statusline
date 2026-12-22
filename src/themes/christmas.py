from . import GOLD, WHITE, canvas, color, finish

LIGHTS = ("255;67;82", GOLD, "80;157;255", WHITE)
GREEN = "48;211;124"


def render(frame: int, model: str, folder: str, language: str = "es") -> str:
    rows = canvas()
    # Un copo visible conserva la sangría aunque se recorte cada línea.
    for y, row in enumerate(rows):
        row[0] = color("+" if y == (frame + 1) % 5 else ".", "170;218;255")
    for x, offset in ((2, 4), (10, 2), (12, 0)):
        y = (frame + offset) % 5
        if y == 3 and x in (2, 10):
            continue
        rows[y][x] = color("_·+."[(frame + x + y) % 4], "170;218;255")

    rows[0][6] = color("★✦"[(frame // 2) % 2], GOLD)
    for y, branch in enumerate(("/●\\", "/●~●\\", "/●●~●●\\"), 1):
        for x, char in enumerate(branch, 6 - y):
            rgb = GREEN
            if char == "●":
                rgb = LIGHTS[(frame + x + y) % 4]
                if (frame + 2 * x + y) % 5 == 0:
                    char = "○"
            rows[y][x] = color(char, rgb)
    for x in range(5, 8):
        rows[4][x] = color("|", "188;122;70")
    return finish(rows, "Feliz Navidad 🎄", GOLD, model, folder, language)
