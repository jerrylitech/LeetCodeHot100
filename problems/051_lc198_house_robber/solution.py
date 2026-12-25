from typing import List, Optional, Dict, Set


class Solution:
    def rob(self, nums: List[int]) -> int:
        """Return max amount of money you can rob without alerting police."""
        # raise NotImplementedError("TODO: implement rob")
        # bottom up
        '''
        if not nums:
            return 0
        if len(nums)==1:
            return nums[0]
        prev2, prev1 = nums[0], max(nums[0],nums[1])
        for i in range(2,len(nums)):
            curr = max(prev2+nums[i], prev1)
            prev2,prev1=prev1,curr
        return prev1
        '''
        # top down
        memo={}
        def dfs(i):
            if i in memo:
                return memo[i]
            if i<0:
                return 0
            memo[i]=max(dfs(i-2)+nums[i],dfs(i-1))
            return memo[i]
        return dfs(len(nums)-1)
