class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        m = defaultdict(list)

        for f in flights:
            f, t, cost = f
            m[f].append((cost,t))
        
        
        prices = [float('inf')] * n

        q = deque([(src,0)])

        while q and k >= 0:
            size = len(q)

            while size > 0:
                node,cur = q.popleft()
                for s in m[node]:
                    cost,ne = s
                    if cur + cost < prices[ne]:
                        prices[ne] = cur + cost
                        q.append((ne,cur+cost))
                size -= 1
            k -= 1

        return prices[dst] if prices[dst] != float('inf') else -1

                    




        

