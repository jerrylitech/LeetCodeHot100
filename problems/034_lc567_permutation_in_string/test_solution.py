from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "s1, s2, expected",
    [
        ("ab", "eidbaooo", True),
        ("ab", "eidboaoo", False)
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(s1: str, s2: str, expected: bool) -> None:
    assert Solution().checkInclusion(s1, s2) == expected
