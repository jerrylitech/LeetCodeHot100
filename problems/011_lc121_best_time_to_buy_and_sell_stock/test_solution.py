from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "prices, expected",
    [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
        ([2, 4, 1], 2)
    ],
    ids=[
        "example_1",
        "example_2",
        "small"
    ],
)
def test_solution(prices: List[int], expected: int) -> None:
    assert Solution().maxProfit(prices) == expected
