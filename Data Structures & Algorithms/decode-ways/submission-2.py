class Solution:
    def numDecodings(self, s: str) -> int:
        
        memo = [0] * len(s)

        def dfs(i):
            if i == len(s):
                return 1
            if i > len(s) or s[i] == "0":
                return 0
            
            
            if memo[i]:
                return memo[i]
            
            one_digit = dfs(i+1)
            two_digit = 0
            if i + 1 < len(s) and (
                s[i] == "1" or s[i] == "2" and
                s[i + 1] in "0123456"
            ):
                two_digit = dfs(i+2)
            
            memo[i] = one_digit + two_digit

            return one_digit + two_digit
        
        return dfs(0)

