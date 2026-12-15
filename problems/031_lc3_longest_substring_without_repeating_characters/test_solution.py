from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "s, expected",
    [
        ("abcabcbb", 3),
        ("bbbbb", 1),
        ("pwwkew", 3),
        ("", 0)
    ],
    ids=[
        "example_1",
        "example_2",
        "example_3",
        "empty"
    ],
)
def test_solution(s: str, expected: int) -> None:
    assert Solution().lengthOfLongestSubstring(s) == expected
