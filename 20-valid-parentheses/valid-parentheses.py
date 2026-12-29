class Solution(object):
    def isValid(self, s):
        open = {"(","[","{"}
        closed = {")","]","}"}
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []
        for bracket in s:
            if bracket in open:
                stack.append(bracket)
            elif bracket in closed:
                if not stack:
                    return False
                else:
                    if stack.pop()!=pairs[bracket]:
                        return False
        return not stack