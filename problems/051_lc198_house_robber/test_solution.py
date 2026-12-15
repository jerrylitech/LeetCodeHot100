from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 2, 3, 1], 4),
        ([2, 7, 9, 3, 1], 12),
        ([0], 0)
    ],
    ids=[
        "example_1",
        "example_2",
        "single_zero"
    ],
)
def test_solution(nums: List[int], expected: int) -> None:
    assert Solution().rob(nums) == expected
