from collections import Counter
class Solution(object):
    def containsDuplicate(self, nums):
        numbers = set(nums)
        if len(numbers) < len(nums):
            return True
        else:
            return False