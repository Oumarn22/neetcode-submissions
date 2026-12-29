class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        dict1 = {}
        dict2 = {}
        for c,d in zip(s, t):
            dict1[c] = dict1.get(c, 0) + 1
            dict2[d] = dict2.get(d, 0) + 1

        if dict1 == dict2:
            return True

        return False
            
        