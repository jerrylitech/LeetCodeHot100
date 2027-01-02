from typing import List, Optional, Dict, Set


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        """Return area of largest rectangle in histogram."""
        # raise NotImplementedError("TODO: implement largestRectangleArea")
        heights = [0] + heights + [0] # Add SENTINELS to begining and end of heights
        stack =[]
        max_area=0
        for i,h in enumerate(heights):
            while stack and heights[stack[-1]]>h: # CONSUMER CONSUMES
                height_record=heights[stack.pop()]
                width=i-stack[-1]-1
                max_area=max(max_area,height_record*width)
            stack.append(i) # PRODUCER PRODUCES
        return max_area
