class Solution:
    def climbStairs(self, n: int) -> int:
        # top down dp
        # mapping = {n:1}

        # def dfs(k):
        #     if k in mapping:
        #         return mapping[k]

        #     if k >= n:
        #         return 0
            
        #     mapping[k] = dfs(k+1) + dfs(k+2)

        #     return mapping[k]
        
        # return dfs(0)

        # bottom up

        dp = [1, 1]
        
        for _ in range(n-1):
            dp.append(dp[-1] + dp[-2])
        return dp[-1]

            

             