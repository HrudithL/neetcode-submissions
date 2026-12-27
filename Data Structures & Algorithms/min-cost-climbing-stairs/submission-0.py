class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        memo = {}
        n = len(cost)
        def dfs(step):
            if step in memo:
                return memo[step]
            
            if step == n:
                return 0

            if step > n:
                return float('inf')

            memo[step] = min(dfs(step + 1), dfs(step + 2)) + cost[step]
            return memo[step]
        
        return min(dfs(0), dfs(1))
        
        