class Solution(object):
    def rob(self, nums):
        if len(nums) <= 2:
            return max(nums)
        else:
            def rob_aux(nums):
        # when the robber is at house number k, he has to choose between robbing it, thus keep its money and the money of houses up until house number k-2, or not robbing it but keeping the money of houses robbed up until house number k-1. 
        # The correct answer is to keep max(rob(k-2)+nums[k],rob(k-1))
                if len(nums) <= 2:
                    return max(nums)
                else:
                    prev1,prev2 = max(nums[0],nums[1]),nums[0]
                    current = 0
                    for k in range(2,len(nums)):
                        current = max(prev1,prev2+nums[k])
                        prev2 = prev1
                        prev1 = current
                    return current
            return max(rob_aux(nums[:-1]),rob_aux(nums[1:]))