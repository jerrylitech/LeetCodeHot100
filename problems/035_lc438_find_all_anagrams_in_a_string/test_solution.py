from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "s, p, expected",
    [
        ("cbaebabacd", "abc", [0, 6]),
        ("abab", "ab", [0, 1, 2])
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(s: str, p: str, expected: List[int]) -> None:
    assert Solution().findAnagrams(s, p) == expected
