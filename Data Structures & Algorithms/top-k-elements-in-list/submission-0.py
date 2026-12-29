class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #We're given an integer array 'nums' and an int 'k'
        #We want to return the k most frequent elements within the array
            #i.e nums[1,2,2,3,3,3], k=2 we want to return the two most frequent elements
            #within the array

        #count occurance of each element
        hm = collections.defaultdict(int)
        arr = []
        for i in nums:
            hm[i] += 1
        #return k elements with most frequent occurances
        for i in range(k):
            max_key = max(hm, key=hm.get)
            hm[max_key] = 0
            arr.append(max_key)
        return arr


        