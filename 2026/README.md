# 🎄 Advent of Code 2026

Python solutions for Advent of Code 2026, managed with an isolated Poetry virtual environment (`2026/.venv`) and shared root [`utils/`](../utils/).

## Progress

| Day | Stars | Solution | Name | Part A | Part B | LOC |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: |
| 01 | | [day01.py](day01.py) | TBD | - | - | - |
| 02 | | [day02.py](day02.py) | TBD | - | - | - |
| 03 | | [day03.py](day03.py) | TBD | - | - | - |
| 04 | | [day04.py](day04.py) | TBD | - | - | - |
| 05 | | [day05.py](day05.py) | TBD | - | - | - |

## Environment & Dependencies

Managed via [`pyproject.toml`](pyproject.toml) and [`poetry.lock`](poetry.lock) (Python `>=3.12`).

| Package | Purpose |
| :--- | :--- |
| `requests` | Authenticated HTTP requests to `adventofcode.com` |
| `beautifulsoup4` + `lxml` | Parsing puzzle descriptions, sample inputs, and submission responses |
| `percache` | Persistent local disk caching to avoid repeat requests |
| `rich` | Formatted terminal logging and timing output |
| `numpy` / `scipy` / `matplotlib` | Grid math, optimization, and visualizations |

## Running

Open any `2026/dayXX.py` file in VS Code and press `F5`, or run from the repository root:

```powershell
2026\.venv\Scripts\python.exe -m 2026.day01
```