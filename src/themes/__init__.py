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


ENGLISH = {
    "Feliz Navidad 🎄": "Merry Christmas 🎄",
    "Día de Muertos": "Day of the Dead",
    "Día de la Tierra": "Earth Day",
    "Feliz Día de Reyes 👑": "Happy Three Kings Day 👑",
    "¡Feliz Año Nuevo! 🎆": "Happy New Year! 🎆",
    "¡Feliz Nochevieja!": "Happy New Year's Eve!",
    "Feliz San Patricio": "Happy St. Patrick's Day",
    "Día de Pi  π = 3.14…": "Pi Day  π = 3.14…",
    "Día del Programador": "Programmer's Day",
    "Feliz San Valentín": "Happy Valentine's Day",
    "¡Era broma!": "April Fools!",
    "Error de compilación ;)": "Compilation error ;)",
}
SPANISH = {
    "Happy Halloween!": "¡Feliz Halloween!",
    "May the Fourth be with you!": "¡Que el 4 te acompañe!",
    "Revenge of the Fifth": "La venganza del quinto",
}


def finish(rows, greeting, rgb, model, folder, language):
    translations = ENGLISH if language == "en" else SPANISH
    greeting = translations.get(greeting, greeting)
    # Mantener el margen incluso si el cliente recorta cada línea.
    for row in rows:
        if row[0] == " ":
            row[0] = color(".", "101;126;161")
    lines = ["".join(row) for row in rows]
    lines[0] += "   \x1b[1m" + color(greeting, rgb)
    lines[1] += f"   \x1b[2m{model} · {folder}{RESET}"
    return "\n".join(lines)


def draw(rows, y, text, rgb):
    """Centra una línea de arte de ancho impar en el lienzo."""
    start = (13 - len(text)) // 2
    for x, char in enumerate(text, start):
        if char != " ":
            rows[y][x] = color(char, rgb)
