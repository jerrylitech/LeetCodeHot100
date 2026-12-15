from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "n, expected",
    [
        (2, 2),
        (3, 3),
        (4, 5)
    ],
    ids=[
        "example_1",
        "example_2",
        "n_4"
    ],
)
def test_solution(n: int, expected: int) -> None:
    assert Solution().climbStairs(n) == expected
