class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        list1 = {}
        list2 = {}
        for i in range(len(s)):
            list1[s[i]] = list1.get(s[i], 0) + 1
            list2[t[i]] = list2.get(t[i], 0) + 1
        return list1 == list2