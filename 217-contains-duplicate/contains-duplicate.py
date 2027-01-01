from collections import Counter
class Solution(object):
    def containsDuplicate(self, nums):
        D = {}
        sorted_nums = sorted(nums)
        for num in sorted_nums:
            if num in D:
                return True
            else:
                D[num]=1
        return False