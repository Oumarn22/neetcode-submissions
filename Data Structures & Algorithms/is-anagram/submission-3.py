class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        list1 = {}
        list2 = {}
        for i, j in zip(s, t):
            list1[i] = list1.get(i, 0) + 1
            list2[j] = list2.get(j, 0) + 1
        return list1 == list2