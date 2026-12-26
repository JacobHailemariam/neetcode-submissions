class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums) + 1)]
        hash_map = {}

        for num in nums:
            hash_map[num] = hash_map.get(num, 0) + 1
        
        for number, counter in hash_map.items():
            buckets[counter].append(number)

        res = []
        for i in range(len(buckets) - 1, 0, -1):
            for numb in buckets[i]:
                res.append(numb)
                if len(res) == k:
                    return res
                
        

        