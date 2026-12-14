class Solution:
    def canJump(self, nums: List[int]) -> bool:
        memo= [0] * len(nums)
        memo[0] = 1
        for i in range(len(nums)):
            if memo[i] == 0:
                return False
            for j in range(i+1, min(i+nums[i]+1,len(memo))):
                memo[j] = 1
        
        return True