class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        listt = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if listt.get(diff) is not None:
                if i > listt.get(diff):
                    return [listt.get(diff), i]
                else:
                    return [i, listt.get(diff)]
            listt[nums[i]] = i
        
        