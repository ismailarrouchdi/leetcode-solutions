class Solution(object):
    def climbStairs(self, n):
        if n == 1 or n == 2:
            return n
        else:
            prev1,prev2 = 2,1
            current = 0
            for i in range(3,n+1):
                current = prev1 + prev2
                prev2 = prev1
                prev1 = current
                
            return current