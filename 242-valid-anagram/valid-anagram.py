class Solution(object):
    def isAnagram(self, s, t):
        s0,t0 = set(s),set(t)
        if s0!=t0:
            return False
        else:
            D0,D1={},{}
            for elem in s0:
                D0[elem]=s.count(elem)
                D1[elem]=t.count(elem)
            return D0==D1