from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "people, expected",
    [
        ([[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]], [[5, 0], [7, 0], [5, 2], [6, 1], [4, 4], [7, 1]]),
        ([[6, 0], [5, 0], [4, 0], [3, 2], [2, 2], [1, 4]], [[4, 0], [5, 0], [2, 2], [3, 2], [1, 4], [6, 0]])
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(people: List[List[int]], expected: List[List[int]]) -> None:
    assert Solution().reconstructQueue(people) == expected
