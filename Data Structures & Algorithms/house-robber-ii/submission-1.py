class Solution:
    def rob(self, nums: List[int]) -> int:
        
        memo = {}

        def dp(i, adj, edge):
            if i >= len(nums):
                return 0
            
            if i == len(nums) - 1 and edge:
                return 0
                
            if (i, adj, edge) in memo:
                return memo[(i, adj, edge)]

            no = dp(i+1, False, edge)
            yes = 0
            if not adj:
                yes = dp(i+1, True, i == 0 or edge) + nums[i]
            
            memo[(i, adj, edge)] = max(yes, no)
            return memo[(i, adj, edge)]
        


        return dp(0, False, False)