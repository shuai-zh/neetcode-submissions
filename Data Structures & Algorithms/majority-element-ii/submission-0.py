class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        nums.sort()

        n = len(nums)

        start = 0
        end = 0
        res = []

        while end < n:
            while end < n and nums[start] == nums[end]:
                end += 1
            if end - start > n//3:
                res.append(nums[start])
            start = end
        if end - start > n//3:
            res.append(nums[start])
        return res

