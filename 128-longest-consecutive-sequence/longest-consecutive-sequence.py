class Solution(object):
    def longestConsecutive(self, nums):
        if len(nums)==0:
            return 0
        else:
            s = set(nums) #removes dupes
            maxcount = 1 
            for x in s:
                if x-1 not in s: #if x-1 is not the beginning of a sequence
                    count = 1
                    i = 1
                    while x+i in s: #while x+i exists in the set
                        count += 1
                        i += 1
                    if count >= maxcount: 
                        maxcount = count
            return maxcount