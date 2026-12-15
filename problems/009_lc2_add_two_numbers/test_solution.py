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
        ([2, 4, 3], [5, 6, 4], [7, 0, 8]),
        ([0], [0], [0]),
        ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9], [8, 9, 9, 9, 0, 0, 0, 1])
    ],
    ids=[
        "example_1",
        "zeros",
        "carries"
    ],
)
def test_solution(v1: List[int], v2: List[int], expected: List[int]) -> None:
    l1 = build_linked_list(v1)
    l2 = build_linked_list(v2)
    res = Solution().addTwoNumbers(l1, l2)
    assert linked_list_to_list(res) == expected
