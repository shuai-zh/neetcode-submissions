class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        l = len(s)

        def isPan(st):
            start = 0
            end = len(st)-1

            while start < end:
                if st[start] != st[end]:
                    return False
                start += 1
                end -= 1
            return True

        def dfs(i,cur):

            if i >= l:
                res.append(cur.copy())
                return
            
            for j in range(i+1,l+1):
                cur_s = s[i:j]
                if isPan(cur_s):
                    cur.append(cur_s)
                    dfs(j,cur)
                    cur.pop()
                
        dfs(0,[])
        return res
                