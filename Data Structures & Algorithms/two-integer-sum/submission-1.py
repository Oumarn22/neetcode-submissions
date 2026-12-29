class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #Create Dictionary
        d = {}
        
        #Start loop
        for i in range(len(nums)):
            #If first number, add to dictionary with index and loop,
            #otherwise subtract number from target and if it's equal to a
            #number in the hashmap, return i and j 
            if i == 0:
                d[nums[i]] = i
            else:
                number = target - nums[i]
                if number in d:
                    return [d.get(number), i]
                else:
                    d[nums[i]] = i

        return False


            

            
        