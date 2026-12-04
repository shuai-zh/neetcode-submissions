class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        digits_map = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        res = []
        if len(digits) == 0:
            return res

        def dfs(i, cur):
            if i >= len(digits):
                res.append(cur)
                return
            s = digits_map[digits[i]]
            
            for j in range(len(s)):
                temp = cur + s[j]
                dfs(i+1,temp)
        
        dfs(0,"")
        return res
            
