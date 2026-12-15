from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "height, expected",
    [
        ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49),
        ([1, 1], 1)
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(height: List[int], expected: int) -> None:
    assert Solution().maxArea(height) == expected
