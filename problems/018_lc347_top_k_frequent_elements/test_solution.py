from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([1, 1, 1, 2, 2, 3], 2, [1, 2]),
        ([1], 1, [1])
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(nums: List[int], k: int, expected: List[int]) -> None:
    res = Solution().topKFrequent(nums, k)
    assert sorted(res) == sorted(expected)
