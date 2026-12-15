from typing import List, Optional


class ListNode:
    """Definition for a singly-linked list node."""

    def __init__(self, val: int = 0, next: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """Reverse a singly linked list and return the new head."""
        raise NotImplementedError("TODO: implement reverseList")
