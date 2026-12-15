from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, target, expected",
    [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1])
    ],
    ids=[
        "example_1",
        "example_2",
        "example_3"
    ],
)
def test_solution(nums: List[int], target: int, expected: List[int]) -> None:
    res = Solution().twoSum(nums, target)
    assert sorted(res) == sorted(expected)
