class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
    
        while l < r:
            mid = (l + r) // 2
            
            # mid in same set as l
            if nums[mid] > nums[r]:
                # now must be on other side
                l = mid + 1

            # mid in same set as r
            elif nums[mid] < nums[r]:
                r = mid 

        return nums[l]
                
