from typing import List, Optional, Dict, Set


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        """Search target in 2D sorted matrix in O(log(m*n))."""
        # raise NotImplementedError("TODO: implement searchMatrix")
        m, n = len(matrix), len(matrix[0])
        left, right = 0, m * n - 1
        while left <= right:
            mid=(left+right)//2
            row=mid//n
            col=mid%n
            if matrix[row][col]==target:
                return True
            elif matrix[row][col]<target:
                left=mid+1
            else:
                right=mid-1
        return False
