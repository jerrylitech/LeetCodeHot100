from typing import List, Optional, Dict, Set


class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        """Return median of two sorted arrays in O(log(m+n))."""
        # raise NotImplementedError("TODO: implement findMedianSortedArrays")'
        if len(nums1)>len(nums2): # ensure nums1 is the smaller array
            nums1,nums2=nums2,nums1
        m,n=len(nums1),len(nums2)
        lo,hi=0,m
        while lo<=hi:
            i=(lo+hi)//2
            j=(m+n+1)//2-i
            left1=nums1[i-1] if i-1>=0 else float("-inf")
            right1=nums1[i] if i<m else float("inf")
            left2=nums2[j-1] if j-1>=0 else float("-inf")
            right2=nums2[j] if j<n else float("inf")
            if left1<=right2 and left2<=right1:
                if (m+n)%2==0:
                    return (max(left1,left2)+min(right1,right2))/2
                else:
                    return max(left1,left2)
            elif left1>right2:
                hi=i-1
            else:
                lo=i+1
        return -1