from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "text1, text2, expected",
    [
        ("abcde", "ace", 3),
        ("abc", "abc", 3),
        ("abc", "def", 0)
    ],
    ids=[
        "example_1",
        "same_string",
        "no_common"
    ],
)
def test_solution(text1: str, text2: str, expected: int) -> None:
    assert Solution().longestCommonSubsequence(text1, text2) == expected
