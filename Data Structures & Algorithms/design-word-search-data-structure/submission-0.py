class WordDictionary:

    def __init__(self):
        self.m = {}
        

    def addWord(self, word: str) -> None:
        s = len(word)
        cur = self.m

        for i in range(s):
            if word[i] not in cur:
                cur[word[i]] = {}
            cur = cur[word[i]]
        
        cur[";"] = {}
        

    def search(self, word: str) -> bool:
        s = len(word)
        cur = self.m

        def dfs(i, cur):
            if i >= s:
                return ";" in cur
            if word[i] != "." and word[i] not in cur:
                return False
            elif word[i] != "." and word[i] in cur:
                return dfs(i+1,cur[word[i]])
            elif word[i] == ".":
                for char in cur:
                    if dfs(i+1,cur[char]):
                        return True
            return False
        return dfs(0,cur)


        
