from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "coins, amount, expected",
    [
        ([1, 2, 5], 11, 3),
        ([2], 3, -1),
        ([1], 0, 0)
    ],
    ids=[
        "example_1",
        "example_2",
        "zero_amount"
    ],
)
def test_solution(coins: List[int], amount: int, expected: int) -> None:
    assert Solution().coinChange(coins, amount) == expected
