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
    "values, expected",
    [
        ([1, 2, 3, 4, 5], [3, 4, 5]),
        ([1, 2, 3, 4, 5, 6], [4, 5, 6]),
        ([1], [1])
    ],
    ids=[
        "odd_length",
        "even_length",
        "single_node"
    ],
)
def test_solution(values: List[int], expected: List[int]) -> None:
    head = build_linked_list(values)
    res = Solution().middleNode(head)
    assert linked_list_to_list(res) == expected
