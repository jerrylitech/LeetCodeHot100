from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "matrix, expected",
    [
        ([["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]], 6),
        ([["0"]], 0),
        ([["1"]], 1)
    ],
    ids=[
        "example_1",
        "zero_matrix",
        "single_one"
    ],
)
def test_solution(matrix: List[List[str]], expected: int) -> None:
    assert Solution().maximalRectangle(matrix) == expected
