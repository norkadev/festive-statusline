# [![Festive Statusline for Claude Code — Christmas, New Year, Valentine's Day, May the Fourth and Halloween](docs/banner-en.gif)](#calendar-and-animations)

[![Listed on ClaudePluginHub](https://www.claudepluginhub.com/badge/norkadev-festive-statusline)](https://www.claudepluginhub.com/plugins/norkadev-festive-statusline?ref=badge)
[![GitHub Release](https://img.shields.io/github/v/release/norkadev/festive-statusline?color=2ea44f)](https://github.com/norkadev/festive-statusline/releases/latest)
[![MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Claude Code 2.1.275+](https://img.shields.io/badge/Claude_Code-2.1.275%2B-d97757)](https://code.claude.com/docs/en/plugins)
[![Python 3.7+](https://img.shields.io/badge/Python-3.7%2B-3776ab)](https://www.python.org/downloads/)
[![Buy me a coffee on Ko-fi](https://img.shields.io/badge/Buy_me_a_coffee-FF5E5B?logo=kofi&logoColor=white)](https://ko-fi.com/norkadev)
[![Sponsor me on GitHub](https://img.shields.io/badge/Sponsor_on_GitHub-24292f?logo=githubsponsors&logoColor=EA4AAA)](https://github.com/sponsors/norkadev)

**English** · [Español](README.es.md)

A five-line animated status line for Claude Code. Follow the local calendar or keep your favorite animation year-round. The current model and project folder stay visible alongside the animation.

[Install](#installation) · [Browse all 15 animations](#calendar-and-animations) · [Customize your status line](#preferences)

## Installation

Use Claude Code 2.1.275 or later, Python 3.7 or later and a UTF-8 terminal with true color and single-cell ambiguous-width symbols. No third-party Python packages are required.

Run these commands one at a time in Claude Code.

```text
/plugin install festive-statusline --marketplace norkadev/festive-statusline
/festive-statusline:setup
```

Setup detects Python on Windows, macOS and Linux and configures the user-level `statusLine` in `~/.claude/settings.json`. Save your previous status line if you want to restore it later.

## Updates

Run these commands in your terminal outside Claude Code.

```sh
claude plugin marketplace update festive-plugins
claude plugin update festive-statusline@festive-plugins
```

Then run these commands separately in Claude Code to refresh the installed path.

```text
/reload-plugins
/festive-statusline:setup
```

## Preferences

Create an optional UTF-8 file named `~/.claude/festive-statusline.json`. If you set `CLAUDE_CONFIG_DIR`, put the file in that directory instead. Changes take effect on the next refresh.

```json
{
  "language": "auto",
  "theme": "auto",
  "disabled": ["april_fools", "halloween"]
}
```

- **Language.** Choose `es` or `en` for greetings. With `auto`, Spanish locales get Spanish greetings and all other locales get English.
- **Fixed animation.** Set `theme` to `"may_fourth"` for lightsabers all year. A fixed theme overrides both the calendar and the disabled list. Use `"default"` for the wave or `"auto"` to follow the calendar.
- **Holidays.** In automatic mode, the wave replaces any theme listed in `disabled`. Remove an ID to re-enable it or set the list to `[]` to enable all holidays.

Missing or invalid JSON restores automatic selection with all holidays enabled. The status line processes model and folder names locally and sends no data to a server.

## Calendar and animations

The GIFs show one cycle at 500 ms per frame. Claude Code requests a refresh every second and on session events.

| Local date | Theme and ID | Preview |
| --- | --- | --- |
| January 1 | New Year<br>`new_year` | ![New Year](docs/previews/en/new_year.gif) |
| January 6 | Three Kings Day<br>`epiphany` | ![Three Kings Day](docs/previews/en/epiphany.gif) |
| February 14 | Valentine's Day<br>`valentine` | ![Valentine's Day](docs/previews/en/valentine.gif) |
| March 14 | Pi Day<br>`pi_day` | ![Pi Day](docs/previews/en/pi_day.gif) |
| March 17 | St. Patrick's Day<br>`patrick` | ![St. Patrick's Day](docs/previews/en/patrick.gif) |
| April 1 | April Fools (simulated error)<br>`april_fools` | ![April Fools (simulated error)](docs/previews/en/april_fools.gif) |
| April 22 | Earth Day<br>`earth` | ![Earth Day](docs/previews/en/earth.gif) |
| May 4 | May the Fourth<br>`may_fourth` | ![May the Fourth](docs/previews/en/may_fourth.gif) |
| May 5 | Revenge of the Fifth<br>`may_fifth` | ![Revenge of the Fifth](docs/previews/en/may_fifth.gif) |
| September 13 (12 in leap years) | Programmer's Day<br>`programmer` | ![Programmer's Day](docs/previews/en/programmer.gif) |
| October 31 | Halloween<br>`halloween` | ![Halloween](docs/previews/en/halloween.gif) |
| November 2 | Day of the Dead<br>`dead` | ![Day of the Dead](docs/previews/en/dead.gif) |
| December 1–30 | Christmas<br>`christmas` | ![Christmas](docs/previews/en/christmas.gif) |
| December 31 | New Year's Eve (looping countdown)<br>`new_year_eve` | ![New Year's Eve (looping countdown)](docs/previews/en/new_year_eve.gif) |
| Other dates | Claude Code wave<br>`default` | ![Claude Code wave](docs/previews/en/default.gif) |

## Local preview

From the repository root, run `python src/preview.py` on Windows or `python3 src/preview.py` on macOS and Linux. Claude Code is optional. The gallery shows every theme regardless of your calendar preferences. Use a terminal with at least 90 columns and 19 rows to compare the original and trimmed output side by side.

Pages rotate every 12 seconds. On Windows, press 1–5 to hold a page or 0 to resume. Press Ctrl+C to exit. Append a frame number for a still preview, such as `python src/preview.py 3`.

To test a specific date in automatic mode, pass `FESTIVE_DATE` in YYYY-MM-DD format. A missing or invalid date uses the local clock.

```sh
echo '{"cwd":"/demo"}' | FESTIVE_DATE=2026-12-25 python3 src/main.py
```

To load a local checkout, run `claude --plugin-dir ./festive-statusline` from its parent folder and invoke `/festive-statusline:setup`. Run setup again if you move the folder. To turn off the status line, restore the old `statusLine` setting or remove that key.

## Try three configurations

The plugin has no separate account or service. Save each example individually in the preferences file, then refresh the status line. The same examples work with the demo input above dated December 25.

| Preferences | Expected result |
| --- | --- |
| `{"language":"en","theme":"christmas"}` | A tree with “Merry Christmas” on any date |
| `{"language":"es","theme":"valentine"}` | A beating heart with “Feliz San Valentín” |
| `{"theme":"auto","disabled":["christmas"]}` | The regular wave instead of the Christmas tree on December 25 |

## Troubleshooting and support

- **Missing bar after an update?** Run `/reload-plugins` and `/festive-statusline:setup` to refresh the path. If Python is missing, install Python 3.7+ and restart your terminal before setup.
- **Unexpected greeting or date?** Check the JSON syntax, theme ID, system locale and `FESTIVE_DATE`. A fixed theme overrides the date.
- **Misaligned symbols?** Try a monospaced font with ambiguous characters set to one cell and compare with the local preview.

For product or security concerns, contact [norkadev](https://github.com/norkadev) through [GitHub Issues](https://github.com/norkadev/festive-statusline/issues). Keep reports free of secrets, private paths and exploit details. For sensitive issues, request a private follow-up.

**Privacy.** The renderer reads session JSON from standard input to display the model and folder name. It reads local preferences, date and locale. It does not log session data, access chat history, send telemetry or contact external services. Setup reads and updates the local Claude Code settings as described above.

## ☕ Buy me a coffee

It started with a Christmas tree. Now there are 15 animations. Who knows what one more coffee might inspire? 🎄

[Buy me a coffee on Ko-fi](https://ko-fi.com/norkadev) or [support my work on GitHub Sponsors](https://github.com/sponsors/norkadev) with a one-time or monthly contribution.

## License

[MIT](LICENSE)
