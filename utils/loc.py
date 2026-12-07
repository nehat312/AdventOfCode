from pathlib import Path


def linecount(filepath: str | Path) -> int:
    """Count non-empty, non-comment lines of Python code in a file."""
    path = Path(filepath)
    if not path.exists():
        return 0

    count = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped and not stripped.startswith("#"):
            count += 1
    return count