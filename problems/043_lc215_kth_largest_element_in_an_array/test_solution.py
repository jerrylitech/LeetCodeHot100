from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([3, 2, 1, 5, 6, 4], 2, 5),
        ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4)
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(nums: List[int], k: int, expected: int) -> None:
    assert Solution().findKthLargest(nums, k) == expected
