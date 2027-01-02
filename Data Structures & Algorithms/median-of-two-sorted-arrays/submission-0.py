class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        s = sorted(nums1 + nums2)
        n = len(s)
        m = n // 2
        
        if n % 2 == 0:
            return (s[m - 1] + s[m]) / 2
        else:
            return s[m]