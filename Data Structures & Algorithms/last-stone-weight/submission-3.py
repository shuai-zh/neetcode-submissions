class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        h = []
        for s in stones:
            heapq.heappush(h, -s)

        while h:
            if len(h) >= 2:
                n1 = -heapq.heappop(h)
                n2 = -heapq.heappop(h)
                n3 = abs(n1-n2)
                if n3 > 0:
                    heapq.heappush(h,-n3)
            else:
                break
        
        return -h[0] if h else 0



