class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums) + 1)]
        dictionary = {}

        for num in nums:
            dictionary[num] = dictionary.get(num, 0) + 1
        
        for number, count in dictionary.items():
            buckets[count].append(number)
        

        result = []
        for z in range(len(buckets) - 1, 0, -1):
            for numbs in buckets[z]:
                result.append(numbs)
                if len(result) == k:
                    return result
        