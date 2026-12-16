class Solution:
    def trap(self, height: List[int]) -> int:

        left_max = [0] * len(height)
        right_max = [0] * len(height)

        cur_left = height[0]
        for i in range(1,len(height)):
            left_max[i] = cur_left
            cur_left = max(cur_left, height[i])
        
        cur_right = height[-1]
        for i in range(len(height)-2,-1,-1):
            right_max[i] = cur_right
            cur_right = max(cur_right, height[i])
        
        res = 0
        for i in range(1,len(height)-1):
            cur = min(left_max[i],right_max[i]) - height[i]
            if cur > 0:
                res += cur
        
        return res

        
        



