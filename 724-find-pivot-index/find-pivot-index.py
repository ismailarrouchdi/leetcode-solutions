class Solution(object):
    def pivotIndex(self, nums):
        pivot_index = -1
        for i in range(len(nums)):
            if sum(nums[:i]) == sum(nums[i+1:]):
                pivot_index = i
                break
        return pivot_index
            
