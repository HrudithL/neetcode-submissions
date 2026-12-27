class Solution:
    def climbStairs(self, n: int) -> int:
        mapping = {n:1}

        def dfs(k):
            if k in mapping:
                return mapping[k]

            if k >= n:
                return 0
            
            mapping[k] = dfs(k+1) + dfs(k+2)

            return mapping[k]
        
        return dfs(0)

            

             