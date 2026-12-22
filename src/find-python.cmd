@echo off
setlocal
set "probe=import sys; sys.exit(1) if sys.version_info < (3,7) else print(sys.executable)"
py -3 -I -c "%probe%" 2>nul && exit /b 0
python -I -c "%probe%" 2>nul && exit /b 0
python3 -I -c "%probe%" 2>nul && exit /b 0
echo Python 3.7+ required 1>&2
exit /b 1
