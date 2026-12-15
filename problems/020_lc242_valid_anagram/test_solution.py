from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "s, t, expected",
    [
        ("anagram", "nagaram", True),
        ("rat", "car", False)
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(s: str, t: str, expected: bool) -> None:
    assert Solution().isAnagram(s, t) == expected
