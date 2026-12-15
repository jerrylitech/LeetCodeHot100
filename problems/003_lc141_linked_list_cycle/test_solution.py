from pathlib import Path
from typing import List, Optional

import pytest

from .solution import ListNode, Solution


def build_cyclic_list(values: List[int], pos: int) -> Optional[ListNode]:
    if not values:
        return None
    nodes = [ListNode(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if 0 <= pos < len(nodes):
        nodes[-1].next = nodes[pos]
    return nodes[0]


@pytest.mark.parametrize(
    "values, pos, expected",
    [
        ([3, 2, 0, -4], 1, True),
        ([1, 2], 0, True),
        ([1], -1, False),
        ([], -1, False),
    ],
    ids=["cycle_at_1", "cycle_at_0", "single_no_cycle", "empty_list"],
)
def test_has_cycle(values: List[int], pos: int, expected: bool) -> None:
    head = build_cyclic_list(values, pos)
    assert Solution().hasCycle(head) == expected
