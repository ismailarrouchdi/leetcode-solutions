import heapq

class Solution(object):
    def findKthLargest(self, nums, k):
        heapq.heapify(nums)
        h = [i for i in nums]
        print(h)
        for i in range(len(h)-k):
            a = heapq.heappop(h)
            print(a)
        return heapq.heappop(h)