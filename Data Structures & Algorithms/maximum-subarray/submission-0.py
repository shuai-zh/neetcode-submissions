class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        pre = 0
        res = -float('inf')

        for num in nums:
            if pre > 0:              
                pre = pre+num
            else:
                pre = num
            
            
            res = max(res,pre)
        
        return res


            