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
        ([4, 2, 1, 3], [1, 2, 3, 4]),
        ([-1, 5, 3, 4, 0], [-1, 0, 3, 4, 5]),
        ([], [])
    ],
    ids=[
        "example_1",
        "example_2",
        "empty"
    ],
)
def test_solution(values: List[int], expected: List[int]) -> None:
    head = build_linked_list(values)
    res = Solution().sortList(head)
    assert linked_list_to_list(res) == expected
