class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        p = set()
        a = set()
        visited = [[0] * len(heights[0]) for _ in range(len(heights))]
        res = []
        directions = [[0,1],[1,0],[-1,0],[0,-1]]

        def dfsP(i,j):
            if visited[i][j] == 3:
                return
            visited[i][j] = 1
            p.add((i,j))

            for dr, dc in directions:
                row, col = i + dr, j + dc
                if row in range(0, len(heights)) and col in range(0, len(heights[0])) and heights[row][col] >= heights[i][j] and visited[row][col] != 1:
                    dfsP(row,col)
            visited[i][j] = 3

        
        def dfsA(i,j):
            if visited[i][j] == 3:
                return
            visited[i][j] = 1
            a.add((i,j))

            for dr, dc in directions:
                row, col = i + dr, j + dc
                
                if row in range(0, len(heights)) and col in range(0, len(heights[0])) and heights[row][col] >= heights[i][j] and visited[row][col] != 1:
                    dfsA(row,col)
            visited[i][j] = 3
        
        for i in range(len(heights)):
            dfsP(i,0)
        visited = [[0] * len(heights[0]) for _ in range(len(heights))]
        for i in range(len(heights)):
            dfsA(i, len(heights[0])-1)
        visited = [[0] * len(heights[0]) for _ in range(len(heights))]
        for j in range(len(heights[0])):
            dfsP(0,j)
        visited = [[0] * len(heights[0]) for _ in range(len(heights))]
        for j in range(len(heights[0])):
            dfsA(len(heights)-1,j)      
        
        for l in p:
            if l in a:
                res.append([l[0],l[1]])
        
        return res





        
