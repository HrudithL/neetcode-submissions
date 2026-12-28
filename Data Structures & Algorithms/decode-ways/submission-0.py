class Solution:
    def numDecodings(self, s: str) -> int:
        
        memo = {}

        def dp(i, prior):

            if i >= len(s):
                return 0

            if prior[0] == '0':
                return 0

            strval = prior + s[i]
            val = int(strval)
        
            if val > 26 or val <= 0:
                return 0

            if str(val) in memo:
                return memo[str(val)]

            # include this number and continue
            # start a new permuatation 
            memo[str(val)] = dp(i+1, str(val)) + dp(i+1, '')

            return memo[str(val)]

            
