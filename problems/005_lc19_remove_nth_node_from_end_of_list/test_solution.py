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
    "values, n, expected",
    [
        ([1, 2, 3, 4, 5], 2, [1, 2, 3, 5]),
        ([1], 1, []),
        ([1, 2], 1, [1]),
        ([1, 2], 2, [2])
    ],
    ids=[
        "example_1",
        "single_node",
        "remove_tail",
        "remove_head"
    ],
)
def test_solution(values: List[int], n: int, expected: List[int]) -> None:
    head = build_linked_list(values)
    res = Solution().removeNthFromEnd(head, n)
    assert linked_list_to_list(res) == expected
