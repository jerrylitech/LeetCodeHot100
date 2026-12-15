from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
        ([], 0)
    ],
    ids=[
        "example_1",
        "example_2",
        "empty"
    ],
)
def test_solution(nums: List[int], expected: int) -> None:
    assert Solution().longestConsecutive(nums) == expected
