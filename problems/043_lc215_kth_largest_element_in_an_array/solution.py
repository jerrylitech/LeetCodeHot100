from typing import List, Optional, Dict, Set
import random


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        """Return kth largest element in nums."""
        # raise NotImplementedError("TODO: implement findKthLargest")
        pivot=random.choice(nums)
        left=[x for x in nums if x>pivot]
        mid=[x for x in nums if x==pivot]
        right=[x for x in nums if x<pivot]
        L=len(left)
        M=len(mid)
        if k<=L:
            return self.findKthLargest(left,k)
        elif k<=L+M:
            return mid[0]
        else:
            return self.findKthLargest(right,k-L-M)
