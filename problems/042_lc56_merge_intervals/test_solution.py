from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "intervals, expected",
    [
        ([[1, 3], [2, 6], [8, 10], [15, 18]], [[1, 6], [8, 10], [15, 18]]),
        ([[1, 4], [4, 5]], [[1, 5]])
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(intervals: List[List[int]], expected: List[List[int]]) -> None:
    assert Solution().merge(intervals) == expected
