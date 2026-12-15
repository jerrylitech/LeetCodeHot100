from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 2, 3, 4], [24, 12, 8, 6]),
        ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0])
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(nums: List[int], expected: List[int]) -> None:
    assert Solution().productExceptSelf(nums) == expected
