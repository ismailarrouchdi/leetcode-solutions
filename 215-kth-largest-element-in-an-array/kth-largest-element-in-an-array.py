import heapq

class Solution(object):
    def findKthLargest(self, nums, k):
        heapq.heapify(nums)
        for i in range(len(nums)-k):
            a = heapq.heappop(nums)
        return heapq.heappop(nums)