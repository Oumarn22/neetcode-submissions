class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {} #Hashmap to store values 
        for s in strs:
            frequency = [0] * 26 #frequency array for each letter
            for c in s:
                frequency[ord(c) - ord("a")]  += 1 #Counts frequency of each letter
            key = tuple(frequency)
            if key not in groups:
                groups[key] = []
            groups[key].append(s)

        return list(groups.values())
            

        