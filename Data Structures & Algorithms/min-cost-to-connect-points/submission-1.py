class DSU:
    def __init__(self,n):
        self.Parent = list(range(n+1))
        self.Size = [1] * (n+1)
    
    def find(self,node):
        if self.Parent[node] != node:
            self.Parent[node] = self.find(self.Parent[node])
        return self.Parent[node]
    
    def union(self, u, v):
        pu = self.find(u)
        pv = self.find(v)
        if pu == pv:
            return False
        if self.Size[pu] < self.Size[pv]:
            pu, pv = pv, pu
        
        self.Size[pu] += self.Size[pv]
        self.Parent[pv] = pu
        return True

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        
        h = []
        edges = []
        n = len(points)

        for i1 in range(len(points)):
            for i2 in range(i1+1,len(points)):
                cost = abs(points[i1][0] - points[i2][0]) + abs(points[i1][1] - points[i2][1])
                edges.append([cost, i1,i2])
        edges.sort()
        
       
        res = 0
        dsu = DSU(n)

        for cost, n1, n2 in edges:
            
            if dsu.union(n1,n2):
                
                res += cost
                
        return res


        


