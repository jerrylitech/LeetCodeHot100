from typing import List, Optional


class ListNode:
    """Definition for a singly-linked list node."""

    def __init__(self, val: int = 0, next: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        """Merge two sorted linked lists and return the head."""
        raise NotImplementedError("TODO: implement mergeTwoLists")
