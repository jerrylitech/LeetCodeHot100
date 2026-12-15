from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "s, k, expected",
    [
        ("ABAB", 2, 4),
        ("AABABBA", 1, 4)
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(s: str, k: int, expected: int) -> None:
    assert Solution().characterReplacement(s, k) == expected
