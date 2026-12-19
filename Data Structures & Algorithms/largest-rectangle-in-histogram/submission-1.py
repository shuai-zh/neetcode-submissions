class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        left_stack = []
        right_stack = []
        left = [0] * len(heights)
        right = [0] * len(heights)

         
        for h in range(len(heights)):
            while left_stack and heights[left_stack[-1]] >= heights[h]:
                left_stack.pop()
            if left_stack:
                left[h] = left_stack[-1]+1
            else:
                left[h] = 0
            left_stack.append(h)
            
        
        for h in range(len(heights)-1,-1,-1):
            while right_stack and heights[right_stack[-1]] >= heights[h]:
                right_stack.pop()
            if right_stack:
                right[h] = right_stack[-1] - 1
            else:
                right[h] = len(heights) -1
            right_stack.append(h)
        
        res = 0
        
        for i in range(len(heights)):
            cur = heights[i] * (right[i]-left[i]+1)
            res = max(cur, res)
        
        return res





        

        

            

