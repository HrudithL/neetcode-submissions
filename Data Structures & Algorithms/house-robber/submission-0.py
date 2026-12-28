class Solution:
    def rob(self, nums: List[int]) -> int:
        
        memo = {}

        def dp(i, adj):
            if i >= len(nums):
                return 0

            # two choices, rob or skip

            no = dp(i+1, False)
            yes = 0

            if not adj:
                yes = dp(i+1, True) + nums[i]

            memo[i] = max(no, yes)
            return memo[i]

        return max(dp(0, False), dp(0, True))