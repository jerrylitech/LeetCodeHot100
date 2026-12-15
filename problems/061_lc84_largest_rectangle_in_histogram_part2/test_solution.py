from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "heights, expected",
    [
        ([2, 1, 5, 6, 2, 3], 10),
        ([2, 4], 4)
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(heights: List[int], expected: int) -> None:
    assert Solution().largestRectangleArea(heights) == expected
