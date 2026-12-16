from typing import List, Optional, Dict, Set


class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        """Find duplicate number in O(1) extra space without modifying nums."""
        # raise NotImplementedError("TODO: implement findDuplicate")
        slow=fast=0
        while True:
            slow=nums[slow]
            fast=nums[nums[fast]]
            if slow == fast:
                break
        slow=0
        while True:
            slow=nums[slow]
            fast=nums[fast]
            if slow == fast:
                return slow
        return -1