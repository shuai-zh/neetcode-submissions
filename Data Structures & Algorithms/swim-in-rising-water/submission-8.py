class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        
        m = len(grid)
        n = len(grid[0])

        shorted = [[0]*m for _ in range(n)]

        h = [(grid[0][0],0,0)]

        directions = [[-1,0],[0,-1],[1,0],[0,1]]
        
        while h:
            cur,i,j = heapq.heappop(h)
            
            if i == m-1 and j == n-1:
                return cur

            shorted[0][0] = 1
            for r, c in directions:
                row = i + r
                col = c + j
                if row in range(m) and col in range(n):
                    if shorted[row][col] == 1:
                        continue
                    shorted[row][col] = 1
                    heapq.heappush(h,(max(cur,grid[row][col]), row, col))
        return  -1             