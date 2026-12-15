from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "numbers, target, expected",
    [
        ([2, 7, 11, 15], 9, [1, 2]),
        ([2, 3, 4], 6, [1, 3]),
        ([-1, 0], -1, [1, 2])
    ],
    ids=[
        "example_1",
        "example_2",
        "example_3"
    ],
)
def test_solution(numbers: List[int], target: int, expected: List[int]) -> None:
    assert Solution().twoSum(numbers, target) == expected
