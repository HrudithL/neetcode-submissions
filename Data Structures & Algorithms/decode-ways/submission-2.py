class Solution:
    def numDecodings(self, s: str) -> int:
        
        memo = {}

        def dp(i, prior):

            if i == len(s):
                return 1 if prior else 0

            if prior and prior[0] == '0':
                return 0

            strval = prior + s[i]
            val = int(strval)
        
            if val > 26 or val <= 0:
                return 0

            if strval in memo:
                return memo[strval]

            # include this number and continue
            # start a new permuatation 
            memo[strval] = dp(i+1, strval) + dp(i+1, '')

            return memo[strval]

        return dp(0, '')
