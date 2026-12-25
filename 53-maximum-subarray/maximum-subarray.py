class Solution(object):
    def maxSubArray(self, nums):
        if len(nums)<=2:
            return max(sum(nums), max(nums))
        else:
            current,best=nums[0],nums[0]
            for x in nums[1:]:
                current = max(x,current+x)
                best = max(best,current)
            return best