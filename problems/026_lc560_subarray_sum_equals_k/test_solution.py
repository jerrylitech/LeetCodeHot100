from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([1, 1, 1], 2, 2),
        ([1, 2, 3], 3, 2),
        ([1, -1, 0], 0, 3)
    ],
    ids=[
        "example_1",
        "example_2",
        "zero_sum"
    ],
)
def test_solution(nums: List[int], k: int, expected: int) -> None:
    assert Solution().subarraySum(nums, k) == expected
