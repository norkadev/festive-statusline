from . import CYAN, GOLD, WHITE, canvas, draw, finish


def render(frame: int, model: str, folder: str, language: str = "es") -> str:
    rows = canvas()
    remaining = 10 - (frame // 2) % 11
    draw(rows, 0, "*  .  *", GOLD)
    draw(rows, 1, ".---.", CYAN)
    draw(rows, 2, f"|{remaining:^3}|", WHITE)
    draw(rows, 3, "'---'", CYAN)
    draw(rows, 4, "+   +" if frame % 2 else "*       *", GOLD)
    return finish(rows, "¡Feliz Nochevieja!", GOLD, model, folder, language)
