from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "word1, word2, expected",
    [
        ("horse", "ros", 3),
        ("intention", "execution", 5),
        ("", "a", 1)
    ],
    ids=[
        "example_1",
        "example_2",
        "empty_to_char"
    ],
)
def test_solution(word1: str, word2: str, expected: int) -> None:
    assert Solution().minDistance(word1, word2) == expected
