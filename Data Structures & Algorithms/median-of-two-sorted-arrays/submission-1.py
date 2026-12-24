class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # median of 2 arrays is the middle, or middle 2 for even length

        # Binary search determines the parition beteween the 2 arrays

        a, b = nums1, nums2
        if len(b) < len(a):
            a, b = b, a
        
        # here 0 and len(a) will end up meaning the amount of elements from A we end up keeping in the left partition
        

        l, r = 0, len(a)
        total = (len(a) + len(b)) 
        half = total // 2 


        a = [float('-inf')] + a + [float('inf')]
        b = [float('-inf')] + b + [float('inf')]
       
        while l <= r:
            # number of elements from a
            mid = (l + r) // 2
            # number of elements from b
            bleft = half - mid 
            
            alval = a[mid]
            blval = b[bleft]

            brval = b[bleft + 1] 
            arval = a[mid + 1] 

            # we found the correct parition
            if alval <= brval and blval <= arval:
                if total % 2 == 0:
                    return (max(blval, alval) + min(brval, arval)) / 2
                return min(brval, arval)

            # determine which one didnt work, 
            elif alval > brval: 
                r = mid - 1
            else:
                l = mid + 1
                
            
            

            

            