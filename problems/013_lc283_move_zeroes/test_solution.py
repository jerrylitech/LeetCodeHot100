from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([0, 1, 0, 3, 12], [1, 3, 12, 0, 0]),
        ([0], [0]),
        ([1, 2, 3], [1, 2, 3])
    ],
    ids=[
        "example_1",
        "single_zero",
        "no_zeros"
    ],
)
def test_solution(nums: List[int], expected: List[int]) -> None:
    Solution().moveZeroes(nums)
    assert nums == expected
