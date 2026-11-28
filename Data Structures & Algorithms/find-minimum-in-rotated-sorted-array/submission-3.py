class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
    
        while l <= r:
            mid = (l + r) // 2
            
            # mid in same set as l
            if nums[l] <= nums[mid]:
                # now must be on other side
                l = mid + 1
            # mid in same set as r
            elif nums[mid] < nums[r]:
                r = mid - 1

        return nums[0] if l == len(nums) or r == 0 else nums[l]
                
