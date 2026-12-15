from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "n, expected",
    [
        (19, True),
        (2, False),
        (1, True)
    ],
    ids=[
        "example_1",
        "example_2",
        "single_1"
    ],
)
def test_solution(n: int, expected: bool) -> None:
    assert Solution().isHappy(n) == expected
