class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        hm = {}
        for i in range(len(nums)):
            if nums[i] - 1 in nums_set:
                continue
            placeholder = nums[i]
            hm[i] = 1
            while placeholder + 1 in nums_set:
                hm[i] += 1
                placeholder = placeholder + 1
        if len(hm) >= 1: 
            return max(hm.values())
        else: 
            return 0 
        