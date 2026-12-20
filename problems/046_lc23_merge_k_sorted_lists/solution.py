from typing import List, Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next

import heapq
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        """Merge k sorted linked lists and return the merged head."""
        # raise NotImplementedError("TODO: implement mergeKLists")
        dummy=ListNode()
        curr=dummy
        heap=[]
        for i,node in enumerate(lists):
            if node:
                heapq.heappush(heap,(node.val,i,node))
        while heap:
            val,i,node=heapq.heappop(heap)
            curr.next=node
            curr=curr.next
            if node.next:
                heapq.heappush(heap,(node.next.val,i,node.next))
        return dummy.next

