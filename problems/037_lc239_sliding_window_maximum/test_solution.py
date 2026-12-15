from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([1, 3, -1, -3, 5, 3, 6, 7], 3, [3, 3, 5, 5, 6, 7]),
        ([1], 1, [1])
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(nums: List[int], k: int, expected: List[int]) -> None:
    assert Solution().maxSlidingWindow(nums, k) == expected
