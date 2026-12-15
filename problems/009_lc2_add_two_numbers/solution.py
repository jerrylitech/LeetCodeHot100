from typing import List, Optional


class ListNode:
    """Definition for a singly-linked list node."""

    def __init__(self, val: int = 0, next: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        """Add two numbers represented by linked lists."""
        raise NotImplementedError("TODO: implement addTwoNumbers")
