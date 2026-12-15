from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 3, 4, 2, 2], 2),
        ([3, 1, 3, 4, 2], 3),
        ([3, 3, 3, 3, 3], 3)
    ],
    ids=[
        "example_1",
        "example_2",
        "all_same"
    ],
)
def test_solution(nums: List[int], expected: int) -> None:
    assert Solution().findDuplicate(nums) == expected
