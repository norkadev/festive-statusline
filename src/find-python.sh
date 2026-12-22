#!/bin/sh
for name in python3 python; do
    path=$("$name" -I -c 'import sys; sys.exit(1) if sys.version_info < (3,7) else print(sys.executable)' 2>/dev/null) || continue
    if [ -x "$path" ]; then
        printf '%s\n' "$path"
        exit 0
    fi
done
echo 'Python 3.7+ required' >&2
exit 1
