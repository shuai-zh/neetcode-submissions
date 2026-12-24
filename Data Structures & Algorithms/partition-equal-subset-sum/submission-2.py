class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        numsSum = sum(nums)

        if numsSum%2 != 0:
            return False
        memo = {}
        
        def dfs(index, target, curSum):
            if index >= len(nums):
                return False
            if (index, curSum) in memo:
                return memo[(index, curSum)]
            if curSum == target:
                return True
            
            for i in range(index, len(nums)):
                if dfs(i+1, target, curSum+nums[i]):
                    memo[(index, curSum)] = True
                    return True
            memo[(index, curSum)] = False
            return False
        
        return dfs(0, numsSum//2, 0)