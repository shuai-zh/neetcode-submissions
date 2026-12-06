class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        m = {}
        h = []
        for t in tasks:
            if t in m:
                m[t] += 1
            else:
                m[t] = 1
        for v in m.values():
            heapq.heappush(h, -v)

        s = 0
        q = []

        while h or q:
            s += 1
            
            if not h:
                s = q[0][0]
            else:
                cnt = 1+ heapq.heappop(h)
                if cnt < 0:
                    q.append([s+n, cnt])

            if q and q[0][0] == s:
                heapq.heappush(h,q.pop(0)[1])
        return s
                

