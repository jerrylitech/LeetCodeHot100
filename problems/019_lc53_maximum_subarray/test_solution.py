from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
        ([1], 1),
        ([5, 4, -1, 7, 8], 23),
        ([-1], -1)
    ],
    ids=[
        "example_1",
        "single_element",
        "example_3",
        "negative_single"
    ],
)
def test_solution(nums: List[int], expected: int) -> None:
    assert Solution().maxSubArray(nums) == expected
