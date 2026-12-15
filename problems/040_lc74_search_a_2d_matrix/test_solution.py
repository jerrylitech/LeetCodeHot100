from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "matrix, target, expected",
    [
        ([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3, True),
        ([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13, False)
    ],
    ids=[
        "found",
        "not_found"
    ],
)
def test_solution(matrix: List[List[int]], target: int, expected: bool) -> None:
    assert Solution().searchMatrix(matrix, target) == expected
