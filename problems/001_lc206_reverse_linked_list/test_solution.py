from pathlib import Path
import sys
from typing import List, Optional

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from solution import ListNode, Solution


def build_linked_list(values: List[int]) -> Optional[ListNode]:
    """Build a singly linked list from a Python list of integers."""
    dummy = ListNode()
    curr = dummy
    for val in values:
        curr.next = ListNode(val)
        curr = curr.next
    return dummy.next


def linked_list_to_list(head: Optional[ListNode]) -> List[int]:
    """Convert a singly linked list back into a Python list of integers."""
    result: List[int] = []
    curr = head
    while curr is not None:
        result.append(curr.val)
        curr = curr.next
    return result


@pytest.mark.parametrize(
    "values, expected",
    [
        ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
        ([1, 2], [2, 1]),
        ([], []),
        ([42], [42]),
        ([-5000, 0, 5000, 0], [0, 5000, 0, -5000]),
    ],
    ids=[
        "example_1",
        "example_2",
        "empty_list",
        "single_node",
        "negative_and_duplicate_values",
    ],
)
def test_reverse_list(values: List[int], expected: List[int]) -> None:
    head = build_linked_list(values)
    reversed_head = Solution().reverseList(head)
    assert linked_list_to_list(reversed_head) == expected
