from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([2, 0, 2, 1, 1, 0], [0, 0, 1, 1, 2, 2]),
        ([2, 0, 1], [0, 1, 2])
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(nums: List[int], expected: List[int]) -> None:
    Solution().sortColors(nums)
    assert nums == expected
