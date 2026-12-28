class Solution:
    def rob(self, nums: List[int]) -> int:
        
        memo = {}

        def dp(i, adj):
            if i >= len(nums):
                return 0
                
            if (i, adj) in memo:
                return memo[(i, adj)]


            no = dp(i+1, False)
            yes = 0
            if not adj:
                yes = dp(i+1, True) + nums[i]
            
            memo[(i, adj)] = max(yes, no)
            return memo[(i, adj)]
        
        return max(dp(1, False), dp(0, True))