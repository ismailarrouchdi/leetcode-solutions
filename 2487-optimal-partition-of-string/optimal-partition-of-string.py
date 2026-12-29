class Solution(object):
    def partitionString(self, s):
        count = 1
        L = []
        for letter in s:
            if letter in L:
                print("+1")
                L = []
                L.append(letter)
                count += 1
            else:
                L.append(letter)
        return count