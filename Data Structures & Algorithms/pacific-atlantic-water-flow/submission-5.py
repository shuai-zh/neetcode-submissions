class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        p = set()
        a = set()
        res = []
        directions = [[0,1],[1,0],[-1,0],[0,-1]]

        def dfsP(i,j, visit):
            if (i,j) in visit:
                return
            visit.add((i,j))

            for dr, dc in directions:
                row, col = i + dr, j + dc
                if row in range(0, len(heights)) and col in range(0, len(heights[0])) and heights[row][col] >= heights[i][j]:
                    dfsP(row,col,visit)
        
        for i in range(len(heights)):
            dfsP(i,0, p)
            dfsP(i, len(heights[0])-1, a)
        
        for j in range(len(heights[0])):
            dfsP(0,j, p)
            dfsP(len(heights)-1,j, a)      
        
        for l in p:
            if l in a:
                res.append([l[0],l[1]])
        
        return res





        
