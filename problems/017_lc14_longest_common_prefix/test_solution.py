from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "strs, expected",
    [
        (["flower", "flow", "flight"], "fl"),
        (["dog", "racecar", "car"], ""),
        (["a"], "a")
    ],
    ids=[
        "example_1",
        "example_2",
        "single_char"
    ],
)
def test_solution(strs: List[str], expected: str) -> None:
    assert Solution().longestCommonPrefix(strs) == expected
