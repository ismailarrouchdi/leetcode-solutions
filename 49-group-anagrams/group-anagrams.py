class Solution(object):
    def groupAnagrams(self, strs):
        D = {}
        for word in strs:
            letters = sorted(word)
            key = "".join(letters)
            if key not in D:
                D[key] = [word]
            else:
                D[key].append(word)
        return list(D.values())