from typing import List, Optional, Dict, Set


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        """Merge all overlapping intervals."""
        # raise NotImplementedError("TODO: implement merge")
        intervals.sort(key=lambda x:x[0])
        res=[intervals[0]]
        for cur in intervals[1:]:
            if cur [0] <= res[-1][1] and cur[1] > res[-1][1]:
                res[-1][1]=cur[1]
            else:
                res.append(cur)
        return res
