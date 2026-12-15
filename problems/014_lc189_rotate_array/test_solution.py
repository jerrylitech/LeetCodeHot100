from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([1, 2, 3, 4, 5, 6, 7], 3, [5, 6, 7, 1, 2, 3, 4]),
        ([-1, -100, 3, 99], 2, [3, 99, -1, -100]),
        ([1, 2], 3, [2, 1])
    ],
    ids=[
        "example_1",
        "example_2",
        "k_greater_than_len"
    ],
)
def test_solution(nums: List[int], k: int, expected: List[int]) -> None:
    Solution().rotate(nums, k)
    assert nums == expected
