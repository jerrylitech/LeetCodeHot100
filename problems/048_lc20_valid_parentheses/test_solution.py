from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "s, expected",
    [
        ("()", True),
        ("()[]{}", True),
        ("(]", False),
        ("([)]", False),
        ("{[]}", True)
    ],
    ids=[
        "simple_paren",
        "all_types",
        "mismatch",
        "wrong_order",
        "nested"
    ],
)
def test_solution(s: str, expected: bool) -> None:
    assert Solution().isValid(s) == expected
