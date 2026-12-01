class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.sort()
        res = []
        i = 0

        for i in range(len(intervals)):
            interval = intervals[i]
            if interval[1] < newInterval[0]:
                res.append(interval)
            elif newInterval[1] >= interval[0]:
                newInterval = [min(newInterval[0],interval[0]), max(newInterval[1], interval[1])]
            else:
                
                break
        res.append(newInterval)
        
        while i < len(intervals) and newInterval[1] < intervals[i][0]:
            res.append(intervals[i])
            i += 1
        
        return res
