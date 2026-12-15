from typing import List, Optional


class ListNode:
    """Definition for a singly-linked list node."""

    def __init__(self, val: int = 0, next: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next


class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """Return the middle node of the linked list."""
        raise NotImplementedError("TODO: implement middleNode")
