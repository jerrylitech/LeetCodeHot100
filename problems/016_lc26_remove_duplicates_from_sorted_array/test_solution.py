from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 1, 2], [1, 2]),
        ([0, 0, 1, 1, 1, 2, 2, 3, 3, 4], [0, 1, 2, 3, 4])
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(nums: List[int], expected: List[int]) -> None:
    k = Solution().removeDuplicates(nums)
    assert k == len(expected)
    assert nums[:k] == expected
