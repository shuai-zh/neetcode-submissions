class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        self.time = float('inf')
        s = [0] *n
        m = defaultdict(list)

        for t in times:
            m[t[0]].append((t[1], t[2]))
        
        shortest = {}
        h = [(0,k)]

        while h:
            cost, node = heapq.heappop(h)
            if node in shortest:
                continue
            shortest[node] = cost
            for n1,t in m[node]:
                if n1 in shortest:
                    continue
                heapq.heappush(h,(cost+t,n1))
            
        

        
        if len(shortest) < n:
            return -1
        
        return max(shortest.values())

            
            
