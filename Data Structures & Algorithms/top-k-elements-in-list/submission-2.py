class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        buckets = [[] for i in range(len(nums) + 1)] #+ 1 since we're using numbers 1 and above
        for n in nums:
            freq[n] = freq.get(n, 0) + 1
        for key,val in freq.items():
            buckets[val].append(key)
        result = []
        for n in range(len(buckets) - 1, 0, -1):
            for item in buckets[n]:
                result.append(item)
                if len(result) == k:
                    return result


        