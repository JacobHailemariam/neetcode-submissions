class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums) + 1)]


        dictionary = {}
        for x in nums:
            dictionary[x] = dictionary.get(x, 0) + 1
        
        for number, count in dictionary.items():
            buckets[count].append(number)
        

        res = []
        for i in range(len(buckets) - 1, 0, -1):
            for numbers in buckets[i]:
                res.append(numbers)
                if len(res) == k:
                    return res
        