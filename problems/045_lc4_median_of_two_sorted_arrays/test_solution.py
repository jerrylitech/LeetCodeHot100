from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums1, nums2, expected",
    [
        ([1, 3], [2], 2.0),
        ([1, 2], [3, 4], 2.5)
    ],
    ids=[
        "odd_total",
        "even_total"
    ],
)
def test_solution(nums1: List[int], nums2: List[int], expected: float) -> None:
    assert pytest.approx(Solution().findMedianSortedArrays(nums1, nums2)) == expected
