class PrefixTree:

    def __init__(self):
        self.m = defaultdict()
        

    def insert(self, word: str) -> None:
        cur = self.m
        for i in range(0, len(word)):
            if word[i] not in cur:
                cur[word[i]] = {}
                
            cur = cur[word[i]]
                
        cur[";"] = {}
            

    def search(self, word: str) -> bool:
        s = len(word)
        cur = self.m

        for i in range(0, len(word)):
            if word[i] not in cur:
                return False
            cur = cur[word[i]]
        return ";" in cur

        

    def startsWith(self, prefix: str) -> bool:
        s = len(prefix)
        cur = self.m

        for i in range(0, len(prefix)):
            if prefix[i] not in cur:
                return False
            cur = cur[prefix[i]]
        return True