from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "s, expected",
    [
        ("3[a]2[bc]", "aaabcbc"),
        ("3[a2[c]]", "accaccacc"),
        ("2[abc]3[cd]ef", "abcabccdcdcdef")
    ],
    ids=[
        "example_1",
        "example_2",
        "example_3"
    ],
)
def test_solution(s: str, expected: str) -> None:
    assert Solution().decodeString(s) == expected
