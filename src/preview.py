"""Vista previa local de las animaciones sin Claude Code."""

import os
import shutil
import sys
import time
from datetime import date

sys.dont_write_bytecode = True
from calendar_engine import EXACT, get_theme
from main import preferences

LANGUAGE = preferences()[2]

DATES = sorted(date(2026, m, d) for m, d in [*EXACT, (9, 13), (12, 25)])
DATES.append(date(2026, 6, 15))


def preview(frame, page=0, size=3, compare=True):
    pages = (len(DATES) + size - 1) // size
    page %= pages
    title = f"Original   {page + 1}/{pages}"
    lines = [title.ljust(46) + "Sin espacios iniciales" if compare else title]
    for day in DATES[page * size:(page + 1) * size]:
        output = get_theme(day).render(frame, "Opus", "demo", LANGUAGE)
        for line in output.splitlines():
            lines.append(line + ("\x1b[47G" + line.lstrip() if compare else ""))
        lines.append("")
    lines[-1] = "1-5 página | 0 auto | Ctrl+C salir" if os.name == "nt" and size == 3 else "Ctrl+C para salir"
    return "\n".join(lines)


def animate():
    if os.name == "nt":
        import msvcrt
        os.system("")
    frame = 0
    fixed = None
    print("\x1b[2J\x1b[?25l", end="")
    try:
        while True:
            width, height = shutil.get_terminal_size()
            size = min(3, max(1, (height - 1) // 6))
            if os.name == "nt" and size == 3 and msvcrt.kbhit():
                key = msvcrt.getwch()
                if key in "012345":
                    fixed = int(key) - 1 if key != "0" else None
            page = frame // 24 if fixed is None else fixed
            output = preview(frame, page, size, width >= 90)
            print("\x1b[H" + output.replace("\n", "\x1b[K\n"),
                  end="\x1b[J", flush=True)
            time.sleep(0.5)
            frame += 1
    except KeyboardInterrupt:
        pass
    finally:
        print("\x1b[0m\x1b[?25h")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) > 1:
        print(preview(int(sys.argv[1]), size=len(DATES),
                      compare=shutil.get_terminal_size().columns >= 90))
    else:
        animate()
