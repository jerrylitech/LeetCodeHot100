from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),
        ([0, 1, 1], []),
        ([0, 0, 0], [[0, 0, 0]])
    ],
    ids=[
        "example_1",
        "example_2",
        "example_3"
    ],
)
def test_solution(nums: List[int], expected: List[List[int]]) -> None:
    res = Solution().threeSum(nums)
    res_sorted = sorted([sorted(t) for t in res])
    exp_sorted = sorted([sorted(t) for t in expected])
    assert res_sorted == exp_sorted
