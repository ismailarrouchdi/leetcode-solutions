class Solution(object):
    def minOperations(self, nums):
        drop_total=0
        for i in range(1,len(nums)):
            if nums[i-1]>nums[i]:
                drop_total+=abs(nums[i]-nums[i-1])
        return drop_total