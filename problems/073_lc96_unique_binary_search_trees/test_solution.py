from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "n, expected",
    [
        (3, 5),
        (1, 1),
        (4, 14)
    ],
    ids=[
        "n_3",
        "n_1",
        "n_4"
    ],
)
def test_solution(n: int, expected: int) -> None:
    assert Solution().numTrees(n) == expected
