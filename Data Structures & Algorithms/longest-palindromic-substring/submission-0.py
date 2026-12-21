class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        def checkForOdd(i):
            left = i
            right = i
            while left>=0 and right< len(s):
                if s[left] == s[right]:
                    left -= 1
                    right += 1
                else:
                    break
            return s[left+1: right]
        
        def checkForEven(i):
            left = i
            right = i+1
            while left >= 0 and right < len(s):
                if s[left] == s[right]:
                    left -= 1
                    right += 1
                else:
                    break
            return s[left+1:right]
        
        res = ""
        resLen = 0

        for i in range(len(s)):
            odd = checkForOdd(i)
            if len(odd) > resLen:
                res = odd
                resLen = len(res)
            
            even = checkForEven(i)
            if len(even) > resLen:
                res = even
                resLen = len(res)




        return res

                