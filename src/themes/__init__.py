"""Cada posición del lienzo representa una celda visible antes de aplicar ANSI."""

RESET = "\x1b[0m"
GOLD = "255;205;74"
CYAN = "93;230;255"
PINK = "255;92;197"
WHITE = "240;249;255"


def color(text, rgb):
    return f"\x1b[38;2;{rgb}m{text}{RESET}"


def canvas():
    return [[" "] * 13 for _ in range(5)]


def finish(rows, greeting, rgb, model, folder):
    lines = ["".join(row) for row in rows]
    lines[0] += "   \x1b[1m" + color(greeting, rgb)
    lines[1] += f"   \x1b[2m{model} · {folder}{RESET}"
    return "\n".join(lines)
