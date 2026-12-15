from typing import List, Optional


class ListNode:
    """Definition for a singly-linked list node."""

    def __init__(self, val: int = 0, next: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """Remove the n-th node from the end of the list and return its head."""
        raise NotImplementedError("TODO: implement removeNthFromEnd")
