from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "temperatures, expected",
    [
        ([73, 74, 75, 71, 69, 72, 76, 73], [1, 1, 4, 2, 1, 1, 0, 0]),
        ([30, 40, 50, 60], [1, 1, 1, 0]),
        ([30, 60, 90], [1, 1, 0])
    ],
    ids=[
        "example_1",
        "example_2",
        "example_3"
    ],
)
def test_solution(temperatures: List[int], expected: List[int]) -> None:
    assert Solution().dailyTemperatures(temperatures) == expected
