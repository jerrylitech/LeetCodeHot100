from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "s, t, expected",
    [
        ("ADOBECODEBANC", "ABC", "BANC"),
        ("a", "a", "a"),
        ("a", "aa", "")
    ],
    ids=[
        "example_1",
        "example_2",
        "example_3"
    ],
)
def test_solution(s: str, t: str, expected: str) -> None:
    assert Solution().minWindow(s, t) == expected
