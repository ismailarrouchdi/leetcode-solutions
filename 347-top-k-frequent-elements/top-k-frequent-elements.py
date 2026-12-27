class Solution(object):
    def topKFrequent(self, nums, k):
        counter = Counter(nums)
        return sorted(counter.keys(),key=counter.get,reverse=True)[:k]