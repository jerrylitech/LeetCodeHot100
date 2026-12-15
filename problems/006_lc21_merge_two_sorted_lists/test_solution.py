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
    "v1, v2, expected",
    [
        ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
        ([], [], []),
        ([], [0], [0])
    ],
    ids=[
        "example_1",
        "both_empty",
        "one_empty"
    ],
)
def test_solution(v1: List[int], v2: List[int], expected: List[int]) -> None:
    l1 = build_linked_list(v1)
    l2 = build_linked_list(v2)
    res = Solution().mergeTwoLists(l1, l2)
    assert linked_list_to_list(res) == expected
