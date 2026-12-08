class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        m = defaultdict(list)

        for fr, to in tickets:
            m[fr].append(to)
        
        for to in m.values():
            to.sort(reverse=True)
        
        res = []
        def dfs(node):
            
            while m[node]:
                ne = m[node].pop()
                dfs(ne)
            
            res.append(node)
        
        
        
        
        dfs("JFK")
        return res[::-1]

