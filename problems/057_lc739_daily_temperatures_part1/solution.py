from typing import List, Optional, Dict, Set


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        """Return days until warmer temperature."""
        # raise NotImplementedError("TODO: implement dailyTemperatures")
        # waiting stack
        stack=[]
        n=len(temperatures)
        res=[0]*n
        for i in range(n):
            while stack and temperatures[i]>temperatures[stack[-1]]: # CONSUMER CONSUMES
                idx=stack.pop()
                res[idx]=i-idx
            stack.append(i) # PRODUCER PRODUCES
        return res
