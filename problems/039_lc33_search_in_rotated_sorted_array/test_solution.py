from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, target, expected",
    [
        ([4, 5, 6, 7, 0, 1, 2], 0, 4),
        ([4, 5, 6, 7, 0, 1, 2], 3, -1),
        ([1], 0, -1)
    ],
    ids=[
        "found",
        "not_found",
        "single_not_found"
    ],
)
def test_solution(nums: List[int], target: int, expected: int) -> None:
    assert Solution().search(nums, target) == expected
