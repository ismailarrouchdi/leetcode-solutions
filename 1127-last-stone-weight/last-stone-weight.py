class Solution(object):
    def lastStoneWeight(self, stones):
        while len(stones)>=2:
            stones.sort()
            max1 = stones.pop()
            max2 = stones.pop()
            if max1!=max2:
                stones.append(max1 - max2)

        return stones[0] if stones else 0