#!/usr/bin/env python3
import json
import os
import sys
import time
from datetime import datetime

sys.dont_write_bytecode = True
import calendar_engine


def read_session():
    try:
        data = json.load(sys.stdin)
    except (ValueError, OSError, RecursionError):
        return {}
    return data if isinstance(data, dict) else {}


def field(obj, key):
    value = obj.get(key) if isinstance(obj, dict) else None
    return value if isinstance(value, str) and value.strip() else ""


def clean(text):
    return "".join(c if c.isprintable() else " " for c in text)


def session_date():
    value = os.getenv("FESTIVE_DATE", "")
    if len(value) == 10:
        try:
            return datetime.strptime(value, "%Y-%m-%d")
        except ValueError:
            pass
    return datetime.now()


def main():
    for stream in (sys.stdin, sys.stdout):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    session = read_session()
    model = field(session.get("model"), "display_name") or "Claude"
    path = (field(session.get("workspace"), "current_dir")
            or field(session, "cwd") or os.getcwd())
    folder = os.path.basename(os.path.normpath(path)) or path
    frame = int(time.time() * 2)
    target_date = session_date()
    theme = calendar_engine.get_theme(target_date)
    print(theme.render(frame, clean(model), clean(folder)), file=sys.stdout)


if __name__ == "__main__":
    main()
