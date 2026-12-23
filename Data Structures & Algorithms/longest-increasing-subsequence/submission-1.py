class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {len(nums)-1: 0}
        length = len(nums)

        def dfs(index, length):
            if index in memo:
                return memo[index]
            cur_max = 0
            for i in range(index+1, length):
                if nums[i] > nums[index]:
                        
                    cur = 1 + dfs(i, length)                       
                    
                    cur_max = max(cur_max, cur)
            
            memo[index] = cur_max
            return cur_max
        dfs(0, length)

        for i in range(length):
            dfs(i, length)
        
        return max(memo.values()) + 1

            


            