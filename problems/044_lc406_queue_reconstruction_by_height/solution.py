from typing import List, Optional, Dict, Set


class Solution:
    def reconstructQueue(self, people: List[List[int]]) -> List[List[int]]:
        """Reconstruct the queue based on height and front count."""
        # raise NotImplementedError("TODO: implement reconstructQueue")
        people.sort(key=lambda x:(x[0],-x[1]), reverse = True) # height descending, front count ascending
        res=[]
        for p in people:
            res.insert(p[1],p)
        return res
