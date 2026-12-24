from typing import List, Optional, Dict, Set


class Solution:
    def climbStairs(self, n: int) -> int:
        """Return distinct ways to climb n steps."""
        # raise NotImplementedError("TODO: implement climbStairs")
        # bottom-up
        '''
        if n<=2:
            return n
        a=1
        b=2
        for _ in range(3,n+1):
            a,b=b,a+b
        return b
        '''
        # top-down
        memo={}
        def dfs(n):
            if n in memo:
                return memo[n]
            if n<=2:
                return n
            memo[n]=dfs(n-1)+dfs(n-2) # memorize the searched/retrieved result
            return memo[n]
        return dfs(n)
