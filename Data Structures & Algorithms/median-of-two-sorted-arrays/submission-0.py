class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # median of 2 arrays is the middle, or middle 2 for even length

        # Binary search determines the parition beteween the 2 arrays

        a, b = nums1, nums2
        if len(b) < len(a):
            a, b = b, a
      
        # 1, 2, 3, 4
        # 5, 6, 7, 8

        l, r = 0, len(a) - 1
        half = (len(a) + len(b)) // 2 
        mid, brval, arval = 0,0,0
        while l <= r:
            # mid is the most right part of A in the left half 
            mid = (l + r) // 2
            
            # the most right part of B in the left half 
            bleft = half - (mid + 1) - 1
            
            brval = b[bleft + 1] if bleft + 1 < len(b) else float('inf')
            arval = a[mid + 1] if mid + 1 < len(a) else float('inf')

            # we found the correct parition
            if a[mid] <= brval and b[bleft] <= arval:
                return min(b[bleft], a[mid]) if (len(a) + len(b)) % 2 == 1 else (max(b[bleft], a[mid]) + min(brval, arval)) / 2

            # determine which one didnt work, 
            elif a[mid] > (b[bleft + 1] if bleft + 1 < len(b) else float('inf')): 
                r = mid - 1
            else:
                l = mid + 1
            
        return min(b[bleft], a[mid]) if (len(a) + len(b)) % 2 == 1 else (max(b[bleft], a[mid]) + min(brval, arval)) / 2
            
            

            

            