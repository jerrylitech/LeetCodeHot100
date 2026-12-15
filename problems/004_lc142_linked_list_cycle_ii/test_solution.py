from pathlib import Path
from typing import List, Optional

import pytest

from .solution import ListNode, Solution


def build_cyclic_list(values: List[int], pos: int):
    if not values:
        return None, None
    nodes = [ListNode(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    cycle_entry = None
    if 0 <= pos < len(nodes):
        nodes[-1].next = nodes[pos]
        cycle_entry = nodes[pos]
    return nodes[0], cycle_entry


@pytest.mark.parametrize(
    "values, pos",
    [
        ([3, 2, 0, -4], 1),
        ([1, 2], 0),
        ([1], -1),
        ([], -1),
    ],
    ids=["cycle_at_1", "cycle_at_0", "single_no_cycle", "empty"],
)
def test_detect_cycle(values: List[int], pos: int) -> None:
    head, expected_node = build_cyclic_list(values, pos)
    result = Solution().detectCycle(head)
    assert result is expected_node
