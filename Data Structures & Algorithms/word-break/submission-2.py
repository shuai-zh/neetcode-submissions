class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = [None] * len(s)
        dic = set(wordDict)
        length = len(s)

        def dfs(index,length):
            if index >= length:
                return True
            
            if memo[index] != None:
                return memo[index]
            
            for i in range(index+1, length+1):
                cur = s[index:i]
                if cur in dic and dfs(i, length):
                    memo[index] = True
                    return True
            memo[index] = False
            return False
        return dfs(0,length)


