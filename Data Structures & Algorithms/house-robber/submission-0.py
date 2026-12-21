class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = [0] * len(nums)

        def dfs(i):
            if i >= len(nums):
                return 0
            if memo[i]:
                return memo[i]
            rob_cur = nums[i] + dfs(i+2)
            rob_next = dfs(i+1)
            memo[i] = max(rob_cur, rob_next)

            return memo[i]
        
        return dfs(0)