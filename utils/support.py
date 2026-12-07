from __future__ import annotations

import logging
import time
from functools import wraps
from pathlib import Path
from typing import Any, Callable

import percache
import requests
from bs4 import BeautifulSoup
from rich.console import Console
from rich.logging import RichHandler
from rich.panel import Panel

# ---------------------------------------------------------------------------
# Paths & Rich Logging Setup
# ---------------------------------------------------------------------------
ROOT_DIR = Path(__file__).resolve().parent.parent
SECRET_DIR = ROOT_DIR / "secret"
CACHE_PATH = ROOT_DIR / ".cache"

console = Console()

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    datefmt="[%X]",
    handlers=[RichHandler(console=console, rich_tracebacks=True, show_path=False)],
)
logger = logging.getLogger("aoc")

# Persistent disk cache (creates .cache.bak / .cache.dat / .cache.dir at repo root)
cache = percache.Cache(str(CACHE_PATH), livesync=True)


# ---------------------------------------------------------------------------
# Secrets & HTTP Session Helpers
# ---------------------------------------------------------------------------
def _read_secret(filename: str) -> str:
    path = SECRET_DIR / filename
    if not path.exists():
        raise FileNotFoundError(
            f"Missing secret file: {path}. Create it before making AoC requests."
        )
    content = path.read_text(encoding="utf-8").strip()
    if not content:
        raise ValueError(f"Secret file is empty: {path}")
    return content


def _get_session_cookie() -> str:
    raw = _read_secret("cookie.txt")
    # Handle either raw cookie value or "session=<value>"
    return raw.removeprefix("session=").strip()


def _get_headers() -> dict[str, str]:
    user_agent = _read_secret("user_agent.txt")
    return {
        "User-Agent": user_agent,
    }


def _get_cookies() -> dict[str, str]:
    return {"session": _get_session_cookie()}


# ---------------------------------------------------------------------------
# Timing Decorator
# ---------------------------------------------------------------------------
def log_time(func: Callable) -> Callable:
    """Decorator that logs execution time of a puzzle part in milliseconds."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_ms = (time.perf_counter() - start) * 1000
        logger.info(f"[bold cyan]{func.__name__}[/] completed in [bold green]{elapsed_ms:.2f} ms[/]", extra={"markup": True})
        return result

    return wrapper


# ---------------------------------------------------------------------------
# Cache Management
# ---------------------------------------------------------------------------
def cache_status(clear: bool = False) -> None:
    """Inspect or delete local percache files at the repo root."""
    cache_files = list(ROOT_DIR.glob(".cache*"))
    if clear:
        cache.close()
        for f in cache_files:
            f.unlink(missing_ok=True)
        logger.info("Cleared local AoC cache files.")
    else:
        if cache_files:
            names = ", ".join(f.name for f in cache_files)
            logger.debug(f"Cache active ({names})")
        else:
            logger.debug("No cache files present yet.")


# ---------------------------------------------------------------------------
# Cached AoC Fetchers
# ---------------------------------------------------------------------------
@cache
def _fetch_input_raw(day: int, year: int) -> str:
    url = f"https://adventofcode.com/{year}/day/{day}/input"
    logger.info(f"Fetching input from {url}")
    resp = requests.get(url, cookies=_get_cookies(), headers=_get_headers(), timeout=15)
    resp.raise_for_status()
    return resp.text


@cache
def _fetch_puzzle_html(day: int, year: int, part: int) -> str:
    """Fetches and caches the puzzle HTML. Raises before caching if Part 2 isn't unlocked."""
    url = f"https://adventofcode.com/{year}/day/{day}"
    logger.info(f"Fetching puzzle page from {url} (part {part})")
    resp = requests.get(url, cookies=_get_cookies(), headers=_get_headers(), timeout=15)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "lxml")
    articles = soup.find_all("article", class_="day-desc")
    if len(articles) < part:
        raise RuntimeError(
            f"Part {part} for {year} Day {day} is not unlocked yet on adventofcode.com."
        )
    return resp.text


# ---------------------------------------------------------------------------
# Public Puzzle API
# ---------------------------------------------------------------------------
def pull_inputdata(day: int, year: int, strip: bool = True) -> list[str]:
    """Return puzzle input as a list of lines."""
    raw = _fetch_input_raw(day, year)
    lines = raw.splitlines()
    return [line.strip() for line in lines] if strip else lines


def pull_puzzle(
    day: int,
    year: int,
    part: int = 1,
    code_block_idx: int = 0,
    strip: bool = True,
    show_story: bool = False,
) -> tuple[str, list[str]]:
    """
    Return (story_text, sample_lines) for the given day/year/part.

    Parameters
    ----------
    day : int
        Puzzle day (1-25).
    year : int
        Puzzle year (e.g., 2026).
    part : int
        1 or 2.
    code_block_idx : int
        Index of the <pre><code> block inside the part's <article> (0 = first, -1 = last).
        If Part 2 reuses Part 1's example and has no <pre><code> block, automatically falls
        back to Part 1's blocks.
    strip : bool
        Whether to strip leading/trailing whitespace on each sample line.
    show_story : bool
        If True, renders the puzzle description in a Rich panel.
    """
    html = _fetch_puzzle_html(day, year, part)
    soup = BeautifulSoup(html, "lxml")
    articles = soup.find_all("article", class_="day-desc")
    article = articles[part - 1]
    story = article.get_text("\n", strip=True)

    if show_story:
        console.print(Panel(story, title=f"AoC {year} — Day {day} (Part {part})", expand=False))

    code_blocks = article.select("pre code")
    if not code_blocks and part == 2:
        # Part 2 frequently reuses Part 1's sample input
        code_blocks = articles[0].select("pre code")

    if not code_blocks:
        logger.warning(f"No <pre><code> sample blocks found for Day {day} Part {part}.")
        return story, []

    raw_sample = code_blocks[code_block_idx].get_text()
    lines = raw_sample.splitlines()
    sample_lines = [line.strip() for line in lines] if strip else lines
    return story, sample_lines


def submit_answer(day: int, year: int, part: int, answer: Any) -> str:
    """Submit an answer to Advent of Code and log the parsed response."""
    url = f"https://adventofcode.com/{year}/day/{day}/answer"
    payload = {"level": str(part), "answer": str(answer)}
    logger.info(f"Submitting Year {year} Day {day} Part {part} -> {answer}")

    resp = requests.post(
        url,
        data=payload,
        cookies=_get_cookies(),
        headers=_get_headers(),
        timeout=15,
    )
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "lxml")
    article = soup.find("article")
    message = article.get_text(" ", strip=True) if article else "No response message parsed."

    if "That's the right answer" in message:
        logger.info(f"[bold green]CORRECT![/] {message}", extra={"markup": True})
    elif "That's not the right answer" in message:
        logger.error(f"[bold red]INCORRECT:[/] {message}", extra={"markup": True})
    elif "You gave an answer too recently" in message:
        logger.warning(f"[bold yellow]RATE LIMITED:[/] {message}", extra={"markup": True})
    else:
        logger.info(message)

    return message