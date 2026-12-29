class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for s in strs:
            # 1. Generate a sorted key from s
                sorted(s)
                key = "".join(sorted(s))

            # 2. If the key doesn't exist in groups,
            #    initialize its value as an empty list
                if key not in groups:
                    groups[key] = []
                
                groups[key].append(s)

            # 3. Append the original string to its group


        # 4. Return all the grouped lists
        return list(groups.values())

        