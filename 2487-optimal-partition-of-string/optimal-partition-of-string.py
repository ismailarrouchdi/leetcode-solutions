class Solution(object):
    def partitionString(self, s):
        count = 1
        L = set()
        for letter in s:
            if letter in L:
                L = {letter}
                count += 1
            else:
                L.add(letter)
        return count