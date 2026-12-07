# 🎄 Advent of Code

Consolidated Python monorepo for [Advent of Code](https://adventofcode.com/) solutions across all years.

**Attribution:** Framework and automation workflow inspired by [Landcruiser87/AdventOfCode](https://github.com/Landcruiser87/AdventOfCode). MANY THANKS for the inspiration and foundation!

## Years

| Year | Directory | Notes |
| :--- | :--- | :--- |
| **2026** | [`2026/`](2026/README.md) | Active — Poetry `.venv` + shared root `utils/` |
| **2025** | [`2025/`](2025/README.md) | Archived via `git subtree` |
| **2024** | [`2024/`](2024/README.md) | Archived via `git subtree` |

## Structure

```text
AdventOfCode/
├── .vscode/          # Interpreter path (active year .venv) & debug launch config
├── 2024/             # 2024 archive
├── 2025/             # 2025 archive
├── 2026/             # Active year solutions & isolated Poetry environment
├── secret/           # Gitignored: cookie.txt & user_agent.txt
├── utils/            # Shared AoC fetcher, percache caching, Rich logging, LOC & template
└── README.md
```

## Setup (New Machine or New Year)

1. **Add AoC credentials** (gitignored under `secret/`):
   * `secret/cookie.txt` — raw `session` cookie value from Chrome DevTools.
   * `secret/user_agent.txt` — contact header, e.g. `github.com/nehat312/AdventOfCode by your.email@example.com`.
2. **Install the active year's Poetry environment:**
   ```powershell
   poetry config virtualenvs.in-project true
   cd 2026
   poetry install
   ```
3. **Point VS Code to the active year** in `.vscode/settings.json`:
   ```json
   "python.defaultInterpreterPath": "${workspaceFolder}/2026/.venv/Scripts/python.exe"
   ```

## Daily Workflow

```powershell
# 1. Create today's script from the template (from repo root)
Copy-Item utils\day_template.py 2026\day01.py

# 2. Update DAY and expected sample answers, then press F5 in VS Code or run:
2026\.venv\Scripts\python.exe -m 2026.day01
```