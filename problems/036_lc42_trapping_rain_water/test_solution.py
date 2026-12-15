from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "height, expected",
    [
        ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
        ([4, 2, 0, 3, 2, 5], 9),
        ([1, 2], 0)
    ],
    ids=[
        "example_1",
        "example_2",
        "small"
    ],
)
def test_solution(height: List[int], expected: int) -> None:
    assert Solution().trap(height) == expected
