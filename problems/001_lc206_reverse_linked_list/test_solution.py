from pathlib import Path
import sys
from typing import List, Optional
import unittest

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


class TestReverseLinkedList(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_example_1(self) -> None:
        head = build_linked_list([1, 2, 3, 4, 5])
        reversed_head = self.solution.reverseList(head)
        self.assertEqual(linked_list_to_list(reversed_head), [5, 4, 3, 2, 1])

    def test_example_2(self) -> None:
        head = build_linked_list([1, 2])
        reversed_head = self.solution.reverseList(head)
        self.assertEqual(linked_list_to_list(reversed_head), [2, 1])

    def test_empty_list(self) -> None:
        head = build_linked_list([])
        reversed_head = self.solution.reverseList(head)
        self.assertEqual(linked_list_to_list(reversed_head), [])

    def test_single_node(self) -> None:
        head = build_linked_list([42])
        reversed_head = self.solution.reverseList(head)
        self.assertEqual(linked_list_to_list(reversed_head), [42])

    def test_negative_and_duplicate_values(self) -> None:
        head = build_linked_list([-5000, 0, 5000, 0])
        reversed_head = self.solution.reverseList(head)
        self.assertEqual(linked_list_to_list(reversed_head), [0, 5000, 0, -5000])


if __name__ == "__main__":
    unittest.main()
