from typing import List, Optional, Dict, Set


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        """Return fewest coins needed to make amount, or -1."""
        # raise NotImplementedError("TODO: implement coinChange")
        if amount <1:
            return 0
        # bottom-up
        '''
        dp=[float('inf')]*(amount+1)
        dp[0]=0
        for i in range(1,amount+1):
            for coin in coins:
                if i-coin>=0:
                    dp[i]=min(dp[i],dp[i-coin]+1)
        return dp[amount] if dp[amount]!=float('inf') else -1
        '''
        # top-down
        memo={}
        def dfs(rem):
            if rem in memo:
                return memo[rem]
            if rem==0:
                return 0
            if rem<0:
                return -1
            min_coins=float('inf')
            for coin in coins:
                res=dfs(rem-coin)
                if res>=0:
                    min_coins=min(min_coins, res+1)
            memo[rem]=min_coins if min_coins!=float('inf') else -1
            return memo[rem]
        return dfs(amount)
                