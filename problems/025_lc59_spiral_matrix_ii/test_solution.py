from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "n, expected",
    [
        (3, [[1, 2, 3], [8, 9, 4], [7, 6, 5]]),
        (1, [[1]])
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(n: int, expected: List[List[int]]) -> None:
    assert Solution().generateMatrix(n) == expected
