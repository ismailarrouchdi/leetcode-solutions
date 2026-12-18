class Solution:
    def twoSum(self, nums, target):
        D = {}
        n = len(nums)
        for i in range(n):
            x = target - nums[i]
            if x not in D:
                D[nums[i]] = i
            else:
                return [D[x], i]

