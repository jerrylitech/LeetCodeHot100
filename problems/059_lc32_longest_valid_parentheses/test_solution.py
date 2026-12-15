from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "s, expected",
    [
        ("(()", 2),
        (")()())", 4),
        ("", 0),
        ("()(())", 6)
    ],
    ids=[
        "example_1",
        "example_2",
        "empty",
        "nested"
    ],
)
def test_solution(s: str, expected: int) -> None:
    assert Solution().longestValidParentheses(s) == expected
