from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums1, m, nums2, n, expected",
    [
        ([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3, [1, 2, 2, 3, 5, 6]),
        ([1], 1, [], 0, [1]),
        ([0], 0, [1], 1, [1])
    ],
    ids=[
        "example_1",
        "example_2",
        "example_3"
    ],
)
def test_solution(nums1: List[int], m: int, nums2: List[int], n: int, expected: List[int]) -> None:
    Solution().merge(nums1, m, nums2, n)
    assert nums1 == expected
