from collections import Counter
class Solution(object):
    def containsDuplicate(self, nums):
        return Counter(nums).most_common(1)[0][1]>1