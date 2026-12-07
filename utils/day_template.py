from __future__ import annotations

import sys
from pathlib import Path

# Ensure repo root is on sys.path whether run via F5, `python 2026/day01.py`, or `-m 2026.day01`
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from utils import support
from utils.loc import linecount
from utils.support import console, log_time, logger

# ---------------------------------------------------------------------------
# Puzzle Configuration
# ---------------------------------------------------------------------------
DAY: int = 1
YEAR: int = 2026
STRIP_INPUT: bool = True

EXPECTED_TEST_A: int | str | None = None
EXPECTED_TEST_B: int | str | None = None


# ---------------------------------------------------------------------------
# Solution Logic
# ---------------------------------------------------------------------------
def parse_data(raw_lines: list[str]) -> list[str]:
    """Transform raw input lines into the working data structure."""
    return raw_lines


def problem_solver(dataset: list[str], part: int) -> int | str:
    parsed = parse_data(dataset)
    if part == 1:
        # TODO: Implement Part A
        return 0
    if part == 2:
        # TODO: Implement Part B
        return 0
    raise ValueError(f"Unsupported part: {part}")


# ---------------------------------------------------------------------------
# Runners
# ---------------------------------------------------------------------------
@log_time
def part_a(data: list[str]) -> int | str:
    logger.info(f"--- Solving {YEAR} Day {DAY:02d} | Part A ---")
    _, test_data = support.pull_puzzle(
        DAY, YEAR, part=1, code_block_idx=0, strip=STRIP_INPUT, show_story=False
    )

    if EXPECTED_TEST_A is not None:
        test_result = problem_solver(test_data, part=1)
        assert test_result == EXPECTED_TEST_A, (
            f"Part A test failed: expected {EXPECTED_TEST_A}, got {test_result}"
        )
        logger.info(f"Part A test passed ({test_result})")

    return problem_solver(data, part=1)


@log_time
def part_b(data: list[str]) -> int | str:
    logger.info(f"--- Solving {YEAR} Day {DAY:02d} | Part B ---")
    _, test_data = support.pull_puzzle(
        DAY, YEAR, part=2, code_block_idx=0, strip=STRIP_INPUT, show_story=False
    )

    if EXPECTED_TEST_B is not None:
        test_result = problem_solver(test_data, part=2)
        assert test_result == EXPECTED_TEST_B, (
            f"Part B test failed: expected {EXPECTED_TEST_B}, got {test_result}"
        )
        logger.info(f"Part B test passed ({test_result})")

    return problem_solver(data, part=2)


def main() -> None:
    data = support.pull_inputdata(DAY, YEAR, strip=STRIP_INPUT)

    # --- Part A ---
    result_a = part_a(data)
    fails_a: list[int | str] = []
    if result_a in fails_a:
        logger.warning(f"Part A answer already tried and failed: {result_a}")
        return
    console.print(f"[bold yellow]Part A Answer:[/] {result_a}")
    # support.submit_answer(DAY, YEAR, 1, result_a)

    # --- Part B ---
    # result_b = part_b(data)
    # fails_b: list[int | str] = []
    # if result_b in fails_b:
    #     logger.warning(f"Part B answer already tried and failed: {result_b}")
    #     return
    # console.print(f"[bold yellow]Part B Answer:[/] {result_b}")
    # support.submit_answer(DAY, YEAR, 2, result_b)

    # --- Stats ---
    loc = linecount(Path(__file__))
    logger.info(f"Lines of code: {loc}")


if __name__ == "__main__":
    main()

########################################################
# Part A Notes:
#
########################################################
# Part B Notes:
#