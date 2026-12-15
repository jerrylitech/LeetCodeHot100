from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, target, expected",
    [
        ([5, 7, 7, 8, 8, 10], 8, [3, 4]),
        ([5, 7, 7, 8, 8, 10], 6, [-1, -1]),
        ([], 0, [-1, -1])
    ],
    ids=[
        "example_1",
        "not_found",
        "empty"
    ],
)
def test_solution(nums: List[int], target: int, expected: List[int]) -> None:
    assert Solution().searchRange(nums, target) == expected
