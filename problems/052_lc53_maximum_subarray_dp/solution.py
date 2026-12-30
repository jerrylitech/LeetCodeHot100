from typing import List, Optional, Dict, Set


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        """Find max subarray sum using DP."""
        # raise NotImplementedError("TODO: implement maxSubArray")
        cur_sum=max_sum=nums[0]
        for num in nums[1:]:
            cur_sum=max(num,cur_sum+num)
            max_sum=max(max_sum,cur_sum)
        return max_sum
