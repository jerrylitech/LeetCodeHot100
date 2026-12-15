from pathlib import Path
from typing import List, Optional

import pytest

from .solution import Solution


@pytest.mark.parametrize(
    "strs, expected",
    [
        (["eat", "tea", "tan", "ate", "nat", "bat"], [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]),
        ([""], [[""]]),
        (["a"], [["a"]])
    ],
    ids=[
        "example_1",
        "empty_str",
        "single_str"
    ],
)
def test_solution(strs: List[str], expected: List[List[str]]) -> None:
    res = Solution().groupAnagrams(strs)
    res_sorted = sorted([sorted(g) for g in res])
    exp_sorted = sorted([sorted(g) for g in expected])
    assert res_sorted == exp_sorted
