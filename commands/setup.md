---
description: Set up the festive status line for the current Claude Code user.
disable-model-invocation: true
---

Respond in the user's language. Only configure the user's status line.

1. Resolve the installed plugin root `${CLAUDE_PLUGIN_ROOT}`. Verify that `src/main.py` exists. Run the bundled interpreter probe from the plugin root. On Windows use `cmd.exe /d /c src\find-python.cmd`, on macOS or Linux use `sh ./src/find-python.sh`. If script execution is restricted, try the same candidates manually without changing execution policies. On Windows try `py -3`, `python`, then `python3`. Elsewhere try `python3`, then `python`. Require Python 3.7 or newer and use the absolute path printed by the successful probe. If detection fails, stop and explain how to install Python.
2. Build a command using that absolute executable and the absolute path to `src/main.py`. Quote each path independently for the actual status line shell, escaping special characters. On Windows use forward slashes and include the call operator if the shell is PowerShell. Never save unresolved variables. Pipe `{}` to this exact command and require success and five output lines before editing anything.
3. Use the user settings directory (`CLAUDE_CONFIG_DIR` or `~/.claude`). Read `settings.json` as UTF-8, using an empty object if absent. Stop on invalid or non-object JSON. If replacing another status line, show the previous status line to the user so they can restore it and confirm replacement. Preserve unrelated keys and extra statusLine fields. Set only `statusLine.type` to `command`, `statusLine.command` to the tested command and `statusLine.refreshInterval` to 1. Use JSON escaping. Never change permissions or the user's festive-statusline.json.
4. Re-read and verify the saved settings. Report the configured path and mention the optional language, theme and disabled preferences in the README.
