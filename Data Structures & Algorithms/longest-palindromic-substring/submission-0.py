class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        memo = {}

        def dp(i, included):
            if i >= len(s):
                return ''
            
            if (i, included) in memo:
                return memo[(i, included)]

            pali = included + s[i]
            val = True
            for j in range(len(pali)//2):
                if pali[j] != pali[-j - 1]:
                    val = False

            # two options: include this value and continue, dont include the prior values -> reset at only this value
            inc = dp(i+1, included + s[i]) # longest palindromic substring continuing
            uninc = dp(i+1, s[i]) # longest palindromic substring starting from here on

            maxx = inc if len(inc) > len(uninc) else uninc

            if val:
                # pali should be considered as part of the maximal palindromic substring
                maxx = maxx if len(maxx) > len(pali) else pali
            
            memo[(i, included)] = maxx
            return maxx
        
        return dp(0, '')
            
            
