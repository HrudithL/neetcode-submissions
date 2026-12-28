from functools import lru_cache

class Solution:
    def rob(self, nums: List[int]) -> int:
        
        # memo = {}
        
        @lru_cache
        def dp(i, adj):
            if i >= len(nums):
                return 0

            # if (i, adj) in memo:
            #     return memo[(i, adj)]

            # two choices, rob or skip

            no = dp(i+1, False)
            yes = 0

            if not adj:
                yes = dp(i+1, True) + nums[i]

            # memo[(i, adj)] = max(no, yes)
            # return memo[(i, adj)]
            return max(no, yes)

        return max(dp(0, False), dp(0, True))