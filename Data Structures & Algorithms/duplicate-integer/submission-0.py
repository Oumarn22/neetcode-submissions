class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        listt = {}
        for i in range(len(nums)):
            if(listt.get(nums[i]) is True):
                return True
            listt[nums[i]] = True
        return False
        
        