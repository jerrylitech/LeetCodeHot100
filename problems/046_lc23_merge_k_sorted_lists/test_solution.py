from pathlib import Path
from typing import List, Optional

import pytest

from .solution import ListNode, Solution


def build_linked_list(values: List[int]) -> Optional[ListNode]:
    dummy = ListNode()
    curr = dummy
    for val in values:
        curr.next = ListNode(val)
        curr = curr.next
    return dummy.next


def linked_list_to_list(head: Optional[ListNode]) -> List[int]:
    result: List[int] = []
    curr = head
    while curr is not None:
        result.append(curr.val)
        curr = curr.next
    return result


@pytest.mark.parametrize(
    "lists_vals, expected",
    [
        ([[1, 4, 5], [1, 3, 4], [2, 6]], [1, 1, 2, 3, 4, 4, 5, 6]),
        ([], []),
        ([[]], []),
    ],
    ids=["example_1", "empty_outer", "empty_inner"],
)
def test_merge_k_lists(lists_vals: List[List[int]], expected: List[int]) -> None:
    lists = [build_linked_list(vals) for vals in lists_vals]
    res = Solution().mergeKLists(lists)
    assert linked_list_to_list(res) == expected
